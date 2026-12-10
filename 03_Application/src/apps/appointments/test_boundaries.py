from datetime import datetime, time, timedelta
from unittest.mock import patch

from django.core.exceptions import ValidationError
from django.db import DataError, IntegrityError, transaction
from django.test import Client, TestCase, override_settings
from django.urls import path, reverse
from django.utils import timezone

from apps.accounts.models import User
from apps.rooms.models import Faculty, Reservation, ReservationSlot, Room
from apps.rooms.services import archive_room, cancel as cancel_room, reserve, set_room_open, sync_completed
from config.urls import urlpatterns as app_urls
from .models import Appointment, OfficeBlock
from .services import cancel, decide, remove_block, request_appointment, save_block, slots, sync_status


def broken_view(request):
    raise RuntimeError("synthetic-internal-detail")


urlpatterns = [path("test-error/", broken_view)] + app_urls


class BoundaryAndStateTests(TestCase):
    def setUp(self):
        self.now = timezone.make_aware(datetime(2026, 12, 10, 9))
        clock = patch("django.utils.timezone.now", return_value=self.now)
        clock.start()
        self.addCleanup(clock.stop)
        self.day = timezone.localdate() + timedelta(days=1)
        self.faculty = Faculty.objects.create(name="Sınır Fakültesi")
        self.room = Room.objects.create(name="Sınır Odası", capacity=6, faculty=self.faculty)
        self.student = User.objects.create_user("boundary", email="boundary@example.test", email_verified=True)
        self.academic = User.objects.create_user("boundary-academic", email="boundary-academic@example.test", role=User.Role.ACADEMIC, email_verified=True)

    def booking(self, duration=1, **kwargs):
        return reserve(self.student.pk, self.room.pk, kwargs.get("day", self.day), kwargs.get("hour", 10), duration,
                       kwargs.get("kind", "individual"), kwargs.get("people"))

    def block(self):
        return save_block(self.academic, self.day, time(14), time(15))

    def test_zero_one_three_four_hour_boundaries(self):
        for duration in [0, 4]:
            with self.subTest(duration=duration), self.assertRaises(ValidationError):
                self.booking(duration)
        for duration in [1, 3]:
            item = self.booking(duration)
            self.assertEqual(item.ends_at - item.starts_at, timedelta(hours=duration))
            self.assertEqual(item.slots.count(), duration)
            cancel_room(item.pk, self.student)

    def test_team_one_two_six_seven_and_capacity_one(self):
        for people in [1, 7]:
            with self.subTest(people=people), self.assertRaises(ValidationError):
                self.booking(kind="team", people=people)
        for people in [2, 6]:
            item = self.booking(kind="team", people=people)
            self.assertEqual(item.people, people)
            cancel_room(item.pk, self.student)
        self.room.capacity = 1
        self.room.save()
        with self.assertRaises(ValidationError):
            self.booking(kind="team", people=2)
        self.assertEqual(self.booking().people, 1)

    def test_today_seventh_and_eighth_day_inclusive(self):
        for offset in [-1, 8]:
            with self.subTest(offset=offset), self.assertRaises(ValidationError):
                self.booking(day=timezone.localdate() + timedelta(days=offset))
        for offset in [0, 7]:
            self.booking(day=timezone.localdate() + timedelta(days=offset))

    def test_exact_hour_has_started_and_invalid_scalar_types_rejected(self):
        with self.assertRaises(ValidationError):
            self.booking(day=timezone.localdate(), hour=9)
        for duration in [True, 1.5, "2", None]:
            with self.subTest(duration=duration), self.assertRaises(ValidationError):
                self.booking(duration)

    def test_twenty_and_two_hundred_forty_minute_blocks(self):
        for start, end, count in [(time(8), time(8, 20), 1), (time(14), time(18), 12)]:
            block = save_block(self.academic, self.day, start, end)
            self.assertEqual(len(slots(block)), count)
        for start, end in [(time(7, 40), time(8)), (time(17, 40), time(18, 20)), (time(9), time(9)),
                           (time(9), time(9, 25)), (time(9), time(13, 20)), (time(10), time(9))]:
            with self.subTest(start=start, end=end), self.assertRaises(ValidationError):
                save_block(self.academic, self.day, start, end)

    def test_topic_service_and_database_boundaries(self):
        block = self.block()
        for length in [9, 201]:
            with self.subTest(length=length), self.assertRaises(ValidationError):
                request_appointment(self.student, block.pk, block.starts_at, "a" * length)
            # PostgreSQL rejects 201 characters at VARCHAR before CHECK evaluation.
            with self.assertRaises((IntegrityError, DataError)), transaction.atomic():
                Appointment.objects.create(block=block, student=self.student, starts_at=block.starts_at, topic="a" * length)
        for length in [10, 200]:
            item = request_appointment(self.student, block.pk, block.starts_at, "a" * length)
            self.assertEqual(len(item.topic), length)
            cancel(self.student, item.pk)

    def test_appointment_cancel_fifty_nine_sixty_sixty_one_pending_and_approved(self):
        block = self.block()
        for status in [Appointment.Status.PENDING, Appointment.Status.APPROVED]:
            for minutes in [59, 60, 61]:
                item = request_appointment(self.student, block.pk, block.starts_at, "Geçerli görüşme konusu")
                item.status = status
                item.save()
                with patch("django.utils.timezone.now", return_value=item.starts_at - timedelta(minutes=minutes)):
                    if minutes < 60:
                        with self.assertRaises(ValidationError):
                            cancel(self.student, item.pk)
                    else:
                        cancel(self.student, item.pk)
                item.refresh_from_db()
                self.assertEqual(item.status, Appointment.Status.CANCELLED if minutes >= 60 else status)
                if minutes == 59:
                    cancel(self.student, item.pk)

    def test_pending_expires_at_start_and_approved_completes_at_end(self):
        block = self.block()
        pending = request_appointment(self.student, block.pk, block.starts_at, "Bekleyen talep konusu")
        with patch("django.utils.timezone.now", return_value=block.starts_at):
            sync_status(Appointment.objects.all(), timezone.now())
        pending.refresh_from_db()
        self.assertEqual(pending.status, Appointment.Status.EXPIRED)
        approved = request_appointment(self.student, block.pk, block.starts_at + timedelta(minutes=20), "Onaylanan talep konusu")
        decide(self.academic, approved.pk, "approve")
        end = approved.starts_at + timedelta(minutes=20)
        sync_status(Appointment.objects.all(), end - timedelta(microseconds=1))
        approved.refresh_from_db()
        self.assertEqual(approved.status, Appointment.Status.APPROVED)
        sync_status(Appointment.objects.all(), end)
        approved.refresh_from_db()
        self.assertEqual(approved.status, Appointment.Status.COMPLETED)

    def test_terminal_appointment_states_cannot_transition(self):
        block = self.block()
        for status in [Appointment.Status.CANCELLED, Appointment.Status.REJECTED, Appointment.Status.EXPIRED, Appointment.Status.COMPLETED]:
            item = Appointment.objects.create(block=block, student=self.student, starts_at=block.starts_at, topic="Terminal durum konusu", status=status)
            for decision in ["approve", "reject"]:
                with self.assertRaises(ValidationError):
                    decide(self.academic, item.pk, decision)
            with self.assertRaises(ValidationError):
                cancel(self.student, item.pk)
            item.refresh_from_db()
            self.assertEqual(item.status, status)

    def test_reservation_completion_and_terminal_states(self):
        item = self.booking()
        sync_completed(Reservation.objects.all(), item.ends_at - timedelta(microseconds=1))
        item.refresh_from_db()
        self.assertEqual(item.status, Reservation.Status.ACTIVE)
        sync_completed(Reservation.objects.all(), item.ends_at)
        item.refresh_from_db()
        self.assertEqual(item.status, Reservation.Status.COMPLETED)
        with self.assertRaises(ValidationError):
            cancel_room(item.pk, self.student)
        self.assertEqual(self.booking(hour=12).status, Reservation.Status.ACTIVE)

    def test_rejection_releases_daily_quota_and_slot(self):
        block = self.block()
        item = request_appointment(self.student, block.pk, block.starts_at, "Geçerli randevu konusu")
        decide(self.academic, item.pk, "reject")
        replacement = request_appointment(self.student, block.pk, block.starts_at, "Yeni randevu konusu")
        self.assertEqual(replacement.status, Appointment.Status.PENDING)

    def test_removed_block_preserves_all_terminal_history(self):
        block = self.block()
        item = request_appointment(self.student, block.pk, block.starts_at, "Geçerli randevu konusu")
        decide(self.academic, item.pk, "approve")
        remove_block(self.academic, block.pk)
        item.refresh_from_db()
        self.assertEqual(item.status, Appointment.Status.CANCELLED)
        self.assertTrue(OfficeBlock.objects.get(pk=block.pk).removed)
        self.assertEqual(item.topic, "Geçerli randevu konusu")

    def test_edit_preserves_booked_slots_and_rejects_removal(self):
        block = self.block()
        request_appointment(self.student, block.pk, block.starts_at, "Geçerli randevu konusu")
        saved = save_block(self.academic, self.day, time(14), time(16), block.pk)
        self.assertEqual(saved.ends_at.hour, 16)
        with self.assertRaises(ValidationError):
            save_block(self.academic, self.day, time(14, 20), time(16), block.pk)
        with patch("django.utils.timezone.now", return_value=block.starts_at):
            for action in [lambda: remove_block(self.academic, block.pk),
                           lambda: save_block(self.academic, self.day, time(15), time(16), block.pk)]:
                with self.assertRaises(ValidationError):
                    action()

    def test_database_prevents_double_room_and_appointment_slots(self):
        booking = self.booking()
        with self.assertRaises(IntegrityError), transaction.atomic():
            ReservationSlot.objects.create(reservation=booking, room=self.room, starts_at=booking.starts_at)
        block = self.block()
        request_appointment(self.student, block.pk, block.starts_at, "Geçerli randevu konusu")
        with self.assertRaises(IntegrityError), transaction.atomic():
            Appointment.objects.create(block=block, student=self.student, starts_at=block.starts_at, topic="Çakışan randevu konusu")

    def test_database_room_capacities_zero_one_twelve_thirteen(self):
        for capacity in [0, 13]:
            with self.assertRaises(IntegrityError), transaction.atomic():
                Room.objects.create(faculty=self.faculty, name=f"Invalid {capacity}", capacity=capacity)
        for capacity in [1, 12]:
            Room.objects.create(faculty=self.faculty, name=f"Valid {capacity}", capacity=capacity)

    def test_database_rejects_case_insensitive_duplicate_email(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.bulk_create([User(username="duplicate", email=self.student.email.upper())])

    def test_closing_preserves_in_progress_and_cancels_only_future(self):
        running = self.booking(hour=10)
        future = self.booking(hour=12)
        with patch("django.utils.timezone.now", return_value=running.starts_at + timedelta(minutes=30)):
            set_room_open(self.room.pk, False)
        running.refresh_from_db()
        future.refresh_from_db()
        self.assertEqual(running.status, Reservation.Status.ACTIVE)
        self.assertEqual(future.status, Reservation.Status.ADMIN_CANCELLED)
        self.assertFalse(future.slots.exists())
        self.assertTrue(running.slots.exists())
        set_room_open(self.room.pk, True)
        future.refresh_from_db()
        self.assertEqual(future.status, Reservation.Status.ADMIN_CANCELLED)

    def test_archive_empty_and_historical_rooms(self):
        empty = Room.objects.create(faculty=self.faculty, name="Empty", capacity=1)
        archive_room(empty.pk)
        self.assertFalse(Room.objects.filter(pk=empty.pk).exists())
        item = self.booking()
        with self.assertRaises(ValidationError):
            archive_room(self.room.pk)
        cancel_room(item.pk, self.student)
        archive_room(self.room.pk)
        self.room.refresh_from_db()
        self.assertTrue(self.room.archived)
        self.assertTrue(Reservation.objects.filter(pk=item.pk).exists())

    def test_history_is_private_and_topic_is_html_escaped(self):
        block = self.block()
        topic = '<script>alert("sentetik")</script>'
        item = request_appointment(self.student, block.pk, block.starts_at, topic)
        self.client.force_login(self.student)
        response = self.client.get(reverse("appointment_history"))
        self.assertNotContains(response, topic)
        self.assertContains(response, "&lt;script&gt;")
        other = User.objects.create_user("private-other", email="private-other@example.test", email_verified=True)
        self.client.force_login(other)
        self.assertNotContains(self.client.get(reverse("appointment_history")), "sentetik")
        self.assertEqual(self.client.post(reverse("appointment_cancel", args=[item.pk])).status_code, 404)

    @override_settings(DEBUG=False, ROOT_URLCONF=__name__)
    def test_500_and_404_hide_internal_details(self):
        client = Client(raise_request_exception=False)
        response = client.get("/test-error/")
        self.assertContains(response, "İşlem tamamlanamadı", status_code=500)
        self.assertNotContains(response, "synthetic-internal-detail", status_code=500)
        self.assertNotContains(response, "Traceback", status_code=500)
        self.assertContains(client.get("/missing-page/"), "Sayfa bulunamadı", status_code=404)
