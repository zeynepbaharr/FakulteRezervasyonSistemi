import re
from datetime import timedelta

from django.conf import settings
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from apps.rooms.models import Faculty, Reservation, Room


class ReservationFlowTests(TestCase):
    def setUp(self):
        faculty = Faculty.objects.create(name="Örnek Fakülte")
        self.room = Room.objects.create(faculty=faculty, name="Örnek Oda", capacity=6)
        self.data = {
            "day": (timezone.localdate() + timedelta(days=1)).isoformat(),
            "hour": 10, "duration": 2, "kind": "team", "people": 4,
        }
        self.schedule_url = reverse("schedule", args=[self.room.pk])

    def make_student(self, username):
        return User.objects.create_user(username=username, email=f"{username}@ogr.universite.edu.tr")

    @override_settings(EMAIL_ACCOUNT_FLOWS=True)
    def test_registration_login_booking_and_cancellation(self):
        credentials = {"email": f"deneme@{settings.STUDENT_EMAIL_DOMAIN}", "password": "Deneme123"}
        response = self.client.post(reverse("register"), {"email": credentials["email"]})
        self.assertRedirects(response, reverse("verification_sent"))
        self.assertFalse(User.objects.filter(email=credentials["email"]).exists())
        verify_path = re.search(r"http://testserver(\S+)", mail.outbox[-1].body)[1]
        self.assertContains(self.client.get(verify_path), "Öğrenci kaydını tamamla")
        self.assertFalse(User.objects.filter(email=credentials["email"]).exists())
        result = self.client.post(verify_path, {
            "first_name": "Örnek", "last_name": "Öğrenci",
            "password": credentials["password"], "confirm_password": credentials["password"],
        })
        self.assertRedirects(result, reverse("login"))
        self.assertTrue(User.objects.get(email=credentials["email"]).email_verified)
        self.assertEqual(self.client.get(verify_path).status_code, 400)
        self.assertNotEqual(User.objects.get(email=credentials["email"]).password, credentials["password"])
        self.assertRedirects(self.client.post(reverse("login"), credentials), reverse("rooms"))
        self.assertContains(self.client.get(self.schedule_url), "Saat tablosu")
        self.assertRedirects(self.client.post(self.schedule_url, self.data), reverse("history"))
        reservation = Reservation.objects.get()
        self.assertEqual(reservation.slots.count(), 2)
        self.assertRedirects(self.client.post(reverse("cancel", args=[reservation.pk])), reverse("history"))
        reservation.refresh_from_db()
        self.assertEqual(reservation.status, Reservation.Status.CANCELLED)
        self.assertFalse(reservation.slots.exists())

    def test_conflict_rolls_back_entire_booking(self):
        self.client.force_login(self.make_student("bir"))
        self.client.post(self.schedule_url, self.data)
        self.client.force_login(self.make_student("iki"))
        response = self.client.post(self.schedule_url, {**self.data, "hour": 9})
        self.assertContains(response, "en az biri dolu")
        self.assertEqual(Reservation.objects.count(), 1)

    def test_cancellation_is_limited_to_owner(self):
        self.client.force_login(self.make_student("sahip"))
        self.client.post(self.schedule_url, self.data)
        booking = Reservation.objects.get()
        self.client.force_login(self.make_student("diger"))
        self.assertEqual(self.client.post(reverse("cancel", args=[booking.pk])).status_code, 404)
        booking.refresh_from_db()
        self.assertEqual(booking.status, Reservation.Status.ACTIVE)

    def test_five_failures_lock_student_login(self):
        student = self.make_student("kilit")
        student.set_password("Deneme123")
        student.save()
        for _ in range(5):
            self.client.post(reverse("login"), {"email": student.email, "password": "Hatalı123"})
        response = self.client.post(reverse("login"), {"email": student.email, "password": "Deneme123"})
        self.assertContains(response, "Hesap geçici olarak kilitli")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_academic_cannot_access_student_rooms(self):
        user = self.make_student("akademisyen")
        user.role = User.Role.ACADEMIC
        user.save()
        self.client.force_login(user)
        self.assertEqual(self.client.get(reverse("rooms")).status_code, 403)


    @override_settings(EMAIL_ACCOUNT_FLOWS=True)
    def test_password_reset_requires_email_link_and_changes_password(self):
        student = User.objects.create_user(
            "reset-user", email="reset@example.test", password="OldPassword42",
        )
        response = self.client.post(reverse("password_reset"), {"email": student.email})
        self.assertRedirects(response, reverse("password_reset_done"))
        link = re.search(r"http://testserver(\S+)", mail.outbox[-1].body)[1]
        response = self.client.get(link)
        form_path = response.url
        invalid = self.client.post(form_path, {"new_password1": "abcdefgh", "new_password2": "abcdefgh"})
        self.assertContains(invalid, "en az bir harf ve bir rakam")
        response = self.client.post(form_path, {
            "new_password1": "NewPassword42", "new_password2": "NewPassword42",
        })
        self.assertRedirects(response, reverse("password_reset_complete"))
        student.refresh_from_db()
        self.assertTrue(student.check_password("NewPassword42"))
        self.assertFalse(self.client.get(link).context["validlink"])

    @override_settings(EMAIL_ACCOUNT_FLOWS=True)
    def test_inactive_account_password_reset_shows_same_message_without_email(self):
        student = User.objects.create_user(
            "disabled-user", email="disabled@example.test", password="OldPassword42", is_active=False,
        )
        response = self.client.post(reverse("password_reset"), {"email": student.email})
        self.assertRedirects(response, reverse("password_reset_done"))
        self.assertFalse(mail.outbox)


    @override_settings(EMAIL_ACCOUNT_FLOWS=False)
    def test_srs_student_registers_and_logs_in_without_email_service(self):
        email = f"direct@{settings.STUDENT_EMAIL_DOMAIN}"
        password = "Deneme123"
        self.assertRedirects(self.client.post(reverse("register"), {
            "email": email, "first_name": "Örnek", "last_name": "Öğrenci",
            "password": password, "confirm_password": password,
        }), reverse("login"))
        self.assertRedirects(self.client.post(reverse("login"), {
            "email": email, "password": password,
        }), reverse("rooms"))
        self.assertFalse(mail.outbox)
        self.assertEqual(self.client.get(reverse("password_reset")).status_code, 404)
