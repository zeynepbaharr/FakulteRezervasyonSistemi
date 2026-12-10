"""Developer verification of every source AC; these tests do not represent UAT."""
from datetime import datetime, time, timedelta
from unittest.mock import patch

from django.conf import settings
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from apps.rooms.models import Faculty, Reservation, Room
from apps.rooms.services import daily_slots, reserve
from .models import Appointment, OfficeBlock
from .services import request_appointment, save_block


class AcceptanceCriteriaTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.faculty = Faculty.objects.create(name="Sentetik Fakülte")
        cls.room = Room.objects.create(faculty=cls.faculty, name="AC Odası", capacity=6)
        cls.student = User.objects.create_user("ac-student", email="ac-student@example.test", password="Synthetic42", email_verified=True)
        cls.other = User.objects.create_user("ac-other", email="ac-other@example.test", email_verified=True)
        cls.academic = User.objects.create_user("ac-academic", email="ac-academic@example.test", role=User.Role.ACADEMIC, password="Synthetic42", faculty=cls.faculty, email_verified=True)
        cls.admin = User.objects.create_superuser("ac-admin", email="ac-admin@example.test")

    def setUp(self):
        self.now = timezone.make_aware(datetime(2026, 12, 10, 14, 30))
        clock = patch("django.utils.timezone.now", return_value=self.now)
        clock.start()
        self.addCleanup(clock.stop)
        self.day = timezone.localdate() + timedelta(days=1)
        self.client.force_login(self.student)

    def registration(self, **extra):
        return self.client.post(reverse("register"), {
            "first_name": "Sentetik", "last_name": "Öğrenci", "email": f"new@{settings.STUDENT_EMAIL_DOMAIN}",
            "password": "Synthetic42", **extra,
        })

    def booking(self, student=None, hour=14, duration=2):
        return reserve((student or self.student).pk, self.room.pk, self.day, hour, duration, "individual", None)

    def book_post(self, **extra):
        return self.client.post(reverse("schedule", args=[self.room.pk]), {
            "day": self.day, "hour": 14, "duration": 2, "kind": "individual", **extra,
        })

    def appointment(self):
        block = save_block(self.academic, self.day, time(14), time(15))
        item = request_appointment(self.student, block.pk, block.starts_at + timedelta(minutes=20), "a" * 10)
        return block, item

    def close_room(self):
        data = {"action": "close_rooms", "_selected_action": self.room.pk}
        response = self.client.post(reverse("admin:rooms_room_changelist"), data)
        self.assertEqual(response.context["total"], 2)
        return self.client.post(reverse("admin:rooms_room_changelist"), data | {"confirm_close": "yes"})

    def test_ac_01_1_student_role_after_registration(self):
        self.assertRedirects(self.registration(), reverse("verification_waiting"))
        self.assertEqual(User.objects.get(email=f"new@{settings.STUDENT_EMAIL_DOMAIN}").role, User.Role.STUDENT)

    def test_ac_01_2_non_student_domain_rejected(self):
        response = self.registration(email="synthetic@example.test")
        self.assertIn("email", response.context["form"].errors)
        self.assertFalse(User.objects.filter(email="synthetic@example.test").exists())

    def test_ac_01_3_seven_character_password_rejected(self):
        response = self.registration(password="Abcd123")
        self.assertIn("password", response.context["form"].errors)

    def test_ac_02_1_academic_home(self):
        self.client.logout()
        response = self.client.post(reverse("login"), {"email": self.academic.email, "password": "Synthetic42"})
        self.assertRedirects(response, reverse("academic_panel"))

    def test_ac_02_2_fifth_failure_locks_correct_password(self):
        self.client.logout()
        data = {"email": self.student.email, "password": "wrong"}
        for _ in range(5):
            self.client.post(reverse("login"), data)
        response = self.client.post(reverse("login"), data | {"password": "Synthetic42"})
        self.assertContains(response, "Hesap geçici olarak kilitli")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_ac_02_3_student_cannot_open_admin(self):
        self.assertContains(self.client.get(reverse("admin:index")), "erişim yetkiniz", status_code=403)

    def test_ac_02_4_inactive_login_rejected(self):
        User.objects.filter(pk=self.student.pk).update(is_active=False)
        self.client.logout()
        response = self.client.post(reverse("login"), {"email": self.student.email, "password": "Synthetic42"})
        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_ac_03_1_three_rooms_and_capacities(self):
        Room.objects.create(faculty=self.faculty, name="İkinci", capacity=2)
        Room.objects.create(faculty=self.faculty, name="Üçüncü", capacity=12)
        response = self.client.get(reverse("rooms"), {"faculty": self.faculty.pk})
        self.assertContains(response, 'data-testid="room-card"', count=3)
        for capacity in (2, 6, 12):
            self.assertContains(response, f"{capacity} kişilik")

    def test_ac_03_2_two_taken_and_twelve_free_slots(self):
        self.booking(hour=10)
        values = dict(daily_slots(self.room, self.day))
        self.assertEqual([h for h,s in values.items() if s == "Dolu"], [10, 11])
        self.assertEqual(list(values.values()).count("Müsait"), 12)

    def test_ac_03_3_started_slots_not_selectable(self):
        response = self.client.get(reverse("schedule", args=[self.room.pk]))
        for hour, status in response.context["slots"]:
            self.assertEqual(status, "Geçmiş" if hour <= 14 else "Müsait")

    def test_ac_04_1_number_active_and_two_busy_slots(self):
        response = self.book_post()
        self.assertRedirects(response, reverse("history"))
        item = Reservation.objects.get()
        self.assertEqual(item.status, Reservation.Status.ACTIVE)
        self.assertEqual(item.slots.count(), 2)
        self.assertContains(self.client.get(reverse("history")), f"Rezervasyon no: {item.pk}")

    def test_ac_04_2_conflict_rejected_without_partial_record(self):
        self.booking(student=self.other)
        self.assertContains(self.book_post(), "en az biri dolu")
        self.assertEqual(Reservation.objects.count(), 1)

    def test_ac_04_3_end_after_twenty_two_rejected(self):
        response = self.book_post(hour=21, duration=2)
        self.assertIn("duration", response.context["form"].errors)
        self.assertFalse(Reservation.objects.exists())

    def test_ac_04_4_third_active_reservation_rejected(self):
        self.booking(hour=8)
        self.booking(hour=10)
        self.assertContains(self.book_post(), "En fazla iki aktif")
        self.assertEqual(Reservation.objects.count(), 2)

    def test_ac_04_5_team_over_capacity_rejected(self):
        response = self.book_post(kind="team", people=7)
        self.assertIn("people", response.context["form"].errors)
        self.assertFalse(Reservation.objects.exists())

    def test_ac_05_1_cancel_at_sixty_releases_slots(self):
        item = self.booking()
        with patch("django.utils.timezone.now", return_value=item.starts_at - timedelta(minutes=60)):
            self.client.post(reverse("cancel", args=[item.pk]))
        item.refresh_from_db()
        self.assertEqual(item.status, Reservation.Status.CANCELLED)
        self.assertFalse(item.slots.exists())
        self.assertEqual(dict(daily_slots(self.room, self.day))[14], "Müsait")

    def test_ac_05_2_cancel_at_fifty_nine_rejected(self):
        item = self.booking()
        with patch("django.utils.timezone.now", return_value=item.starts_at - timedelta(minutes=59)):
            response = self.client.post(reverse("cancel", args=[item.pk]), follow=True)
        self.assertContains(response, "en az 60 dakika")
        item.refresh_from_db()
        self.assertEqual(item.status, Reservation.Status.ACTIVE)

    def test_ac_05_3_foreign_reservation_cannot_be_cancelled(self):
        item = self.booking(student=self.other)
        self.assertEqual(self.client.post(reverse("cancel", args=[item.pk])).status_code, 404)
        item.refresh_from_db()
        self.assertEqual(item.status, Reservation.Status.ACTIVE)

    def test_ac_06_1_office_hour_creates_three_slots(self):
        self.client.force_login(self.academic)
        self.assertRedirects(self.client.post(reverse("block_add"), {"day": self.day, "start": "14:00", "end": "15:00"}), reverse("academic_panel"))
        self.client.force_login(self.student)
        self.assertContains(self.client.get(reverse("availability", args=[self.academic.pk])), "Talep et", count=3)

    def test_ac_06_2_overlapping_office_hour_rejected(self):
        save_block(self.academic, self.day, time(14), time(15))
        self.client.force_login(self.academic)
        response = self.client.post(reverse("block_add"), {"day": self.day, "start": "14:40", "end": "15:40"})
        self.assertContains(response, "çakışıyor")
        self.assertEqual(OfficeBlock.objects.count(), 1)

    def test_ac_06_3_invalid_block_duration_and_hours_rejected(self):
        self.client.force_login(self.academic)
        for start, end in [("14:00", "14:25"), ("17:00", "19:00")]:
            response = self.client.post(reverse("block_add"), {"day": self.day, "start": start, "end": end})
            self.assertTrue(response.context["form"].errors)
        self.assertFalse(OfficeBlock.objects.exists())

    def test_ac_07_1_ten_character_topic_pending_and_busy(self):
        block = save_block(self.academic, self.day, time(14), time(15))
        start = block.starts_at + timedelta(minutes=20)
        response = self.client.post(reverse("appointment_book", args=[block.pk, int(start.timestamp())]), {"topic": "a" * 10})
        self.assertRedirects(response, reverse("appointment_history"))
        self.assertEqual(Appointment.objects.get().status, Appointment.Status.PENDING)
        self.assertContains(self.client.get(reverse("availability", args=[self.academic.pk])), "Dolu", count=1)

    def test_ac_07_2_second_same_day_request_rejected(self):
        block, _ = self.appointment()
        response = self.client.post(reverse("appointment_book", args=[block.pk, int(block.starts_at.timestamp())]), {"topic": "a" * 10})
        self.assertContains(response, "aynı gün için aktif")
        self.assertEqual(Appointment.objects.count(), 1)

    def test_ac_07_3_nine_character_topic_rejected(self):
        block = save_block(self.academic, self.day, time(14), time(15))
        response = self.client.post(reverse("appointment_book", args=[block.pk, int(block.starts_at.timestamp())]), {"topic": "a" * 9})
        self.assertIn("topic", response.context["form"].errors)
        self.assertFalse(Appointment.objects.exists())

    def test_ac_07_4_cancel_approved_two_hours_before(self):
        block, item = self.appointment()
        item.status = Appointment.Status.APPROVED
        item.save()
        with patch("django.utils.timezone.now", return_value=item.starts_at - timedelta(hours=2)):
            self.client.post(reverse("appointment_cancel", args=[item.pk]))
        item.refresh_from_db()
        self.assertEqual(item.status, Appointment.Status.CANCELLED)
        self.assertNotContains(self.client.get(reverse("availability", args=[self.academic.pk])), "Dolu")

    def test_ac_08_1_approved_shown_in_student_history(self):
        _, item = self.appointment()
        self.client.force_login(self.academic)
        self.client.post(reverse("appointment_decide", args=[item.pk, "approve"]))
        self.client.force_login(self.student)
        self.assertContains(self.client.get(reverse("appointment_history")), "Onaylandı")

    def test_ac_08_2_reject_releases_slot(self):
        _, item = self.appointment()
        self.client.force_login(self.academic)
        self.client.post(reverse("appointment_decide", args=[item.pk, "reject"]))
        item.refresh_from_db()
        self.assertEqual(item.status, Appointment.Status.REJECTED)
        self.client.force_login(self.student)
        self.assertNotContains(self.client.get(reverse("availability", args=[self.academic.pk])), "Dolu")

    def test_ac_08_3_foreign_academic_cannot_approve(self):
        _, item = self.appointment()
        self.client.force_login(User.objects.create_user("foreign", email="foreign@example.test", role=User.Role.ACADEMIC, email_verified=True))
        self.assertEqual(self.client.post(reverse("appointment_decide", args=[item.pk, "approve"])).status_code, 404)
        item.refresh_from_db()
        self.assertEqual(item.status, Appointment.Status.PENDING)

    def test_ac_09_1_room_capacity_twelve_visible(self):
        self.client.force_login(self.admin)
        self.assertEqual(self.client.post(reverse("admin:rooms_room_add"), {"faculty": self.faculty.pk, "name": "On iki", "capacity": 12}).status_code, 302)
        self.client.force_login(self.student)
        self.assertContains(self.client.get(reverse("rooms")), "On iki")

    def test_ac_09_2_room_capacity_thirteen_rejected(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse("admin:rooms_room_add"), {"faculty": self.faculty.pk, "name": "On üç", "capacity": 13})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Room.objects.filter(name="On üç").exists())

    def test_ac_09_3_close_cancels_two_future_reservations(self):
        self.booking(hour=10)
        self.booking(student=self.other, hour=14)
        self.client.force_login(self.admin)
        self.assertEqual(self.close_room().status_code, 302)
        self.assertEqual(Reservation.objects.filter(status=Reservation.Status.ADMIN_CANCELLED).count(), 2)
        self.room.refresh_from_db()
        self.assertFalse(self.room.is_open)

    def test_ac_09_4_closed_room_cannot_be_booked(self):
        Room.objects.filter(pk=self.room.pk).update(is_open=False)
        self.assertContains(self.book_post(), "Bu oda şu anda kapalı.")
        self.assertFalse(Reservation.objects.exists())

    def academic_data(self):
        return {"username": "new-academic", "email": "new-academic@example.test", "first_name": "Sentetik", "last_name": "Akademisyen",
                "faculty": self.faculty.pk, "password1": "Synthetic42", "password2": "Synthetic42"}

    def test_ac_10_1_new_academic_visible(self):
        self.client.force_login(self.admin)
        self.assertEqual(self.client.post(reverse("admin:accounts_user_add"), self.academic_data()).status_code, 302)
        self.client.force_login(self.student)
        academic = User.objects.get(email="new-academic@example.test")
        response = self.client.get(reverse("academics"))
        self.assertContains(response, "Sentetik Akademisyen")
        self.assertContains(response, reverse("availability", args=[academic.pk]))

    def test_ac_10_2_duplicate_academic_email_rejected(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse("admin:accounts_user_add"), self.academic_data() | {"email": self.academic.email.upper()})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(User.objects.filter(email=self.academic.email).count(), 1)

    def test_ac_10_3_deactivation_prevents_login(self):
        self.client.force_login(self.admin)
        self.client.post(reverse("admin:accounts_user_changelist"), {"action": "deactivate", "_selected_action": self.student.pk})
        self.client.logout()
        self.client.post(reverse("login"), {"email": self.student.email, "password": "Synthetic42"})
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_ac_10_4_faculty_and_date_filter(self):
        wanted = self.booking()
        other_faculty = Faculty.objects.create(name="Başka Fakülte")
        other_room = Room.objects.create(faculty=other_faculty, name="Başka Oda", capacity=2)
        reserve(self.other.pk, other_room.pk, self.day, 14, 1, "individual", None)
        self.client.force_login(self.admin)
        response = self.client.get(reverse("admin:rooms_reservation_changelist"), {"room__faculty__id__exact": self.faculty.pk,
            "starts_at__year": self.day.year, "starts_at__month": self.day.month, "starts_at__day": self.day.day})
        self.assertEqual(list(response.context["cl"].result_list), [wanted])
