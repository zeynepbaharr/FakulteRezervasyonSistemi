from datetime import datetime, timedelta
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from .models import Faculty, Reservation, Room


class BookingRuleTests(TestCase):
    def setUp(self):
        self.now = timezone.make_aware(datetime(2026, 12, 9, 14, 30))
        clock = patch("django.utils.timezone.now", return_value=self.now)
        clock.start()
        self.addCleanup(clock.stop)
        self.student = User.objects.create_user("boundary-student", email="rules@example.test", email_verified=True)
        self.client.force_login(self.student)
        faculty = Faculty.objects.create(name="Mühendislik")
        self.room = Room.objects.create(faculty=faculty, name="Atlas", capacity=6)
        self.today = self.now.date()
        self.url = reverse("schedule", args=[self.room.pk])

    def book(self, day=None, **overrides):
        data = {"day": day or self.today, "hour": 16, "duration": 1, "kind": "individual"}
        return self.client.post(self.url, data | overrides)

    def test_seven_day_boundary(self):
        for offset in (-1, 8):
            with self.subTest(offset=offset):
                response = self.book(self.today + timedelta(days=offset))
                self.assertFormError(response.context["form"], "day", "Bugün ile yedi gün sonrası arasında bir tarih seçin.")
        self.assertRedirects(self.book(self.today + timedelta(days=7)), reverse("history"))

    def test_started_slot_cannot_be_booked(self):
        response = self.book(hour=14)
        self.assertFormError(response.context["form"], "hour", "Başlamış zaman dilimini seçemezsiniz.")
        self.assertFalse(Reservation.objects.exists())

    def test_calendar_contains_fourteen_rows_and_disables_past_hours(self):
        slots = self.client.get(self.url).context["slots"]
        self.assertEqual(len(slots), 14)
        self.assertEqual(slots[0], (8, "Geçmiş"))
        self.assertEqual(slots[-1], (21, "Müsait"))

    def test_end_time_cannot_exceed_closing_hour(self):
        response = self.book(hour=21, duration=2)
        self.assertFormError(response.context["form"], "duration", "08.00–22.00 içinde ardışık 1–3 saat seçin.")
        self.assertRedirects(self.book(hour=21, duration=1), reverse("history"))

    def test_team_cannot_exceed_capacity(self):
        response = self.book(kind="team", people=7)
        self.assertFormError(response.context["form"], "people", "Ekip kişi sayısı 2 ile oda kapasitesi arasında olmalıdır.")
        self.assertRedirects(self.book(kind="team", people=6), reverse("history"))
        self.assertEqual(Reservation.objects.get().people, 6)

    def test_third_active_reservation_is_rejected(self):
        self.assertRedirects(self.book(hour=16), reverse("history"))
        self.assertRedirects(self.book(hour=17), reverse("history"))
        response = self.book(hour=18)
        self.assertContains(response, "En fazla iki aktif rezervasyonunuz olabilir.")
        self.assertEqual(Reservation.objects.count(), 2)

    def test_cancel_at_exactly_sixty_minutes(self):
        for hour, minutes in [(16, 59), (17, 60), (18, 61)]:
            with self.subTest(minutes=minutes):
                self.book(hour=hour)
                item = Reservation.objects.latest("id")
                cutoff = item.starts_at - timedelta(minutes=minutes)
                with patch("django.utils.timezone.now", return_value=cutoff):
                    self.client.post(reverse("cancel", args=[item.pk]))
                item.refresh_from_db()
                expected = Reservation.Status.CANCELLED if minutes >= 60 else Reservation.Status.ACTIVE
                self.assertEqual(item.status, expected)

    def test_admin_history_updates_completed_status(self):
        self.book()
        item = Reservation.objects.get()
        admin = User.objects.create_superuser("boundary-admin", email="adminrules@example.test")
        self.client.force_login(admin)
        with patch("django.utils.timezone.now", return_value=item.ends_at):
            self.assertEqual(self.client.get(reverse("admin:rooms_reservation_changelist")).status_code, 200)
        item.refresh_from_db()
        self.assertEqual(item.status, Reservation.Status.COMPLETED)

    def test_room_search_filters_by_faculty(self):
        other = Faculty.objects.create(name="Fen")
        Room.objects.create(faculty=other, name="Çınar", capacity=4)
        response = self.client.get(reverse("rooms"), {"faculty": other.pk})
        self.assertContains(response, "Çınar")
        self.assertNotContains(response, "Atlas")


    def test_started_reservation_does_not_count_toward_future_quota(self):
        Reservation.objects.create(
            student=self.student, room=self.room, starts_at=self.now - timedelta(minutes=30),
            ends_at=self.now + timedelta(minutes=30), people=1,
        )
        self.assertRedirects(self.book(hour=16), reverse("history"))
        self.assertRedirects(self.book(hour=17), reverse("history"))
        self.assertContains(self.book(hour=18), "En fazla iki aktif rezervasyonunuz olabilir.")
