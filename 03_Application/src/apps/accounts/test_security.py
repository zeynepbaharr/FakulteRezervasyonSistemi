from datetime import datetime, timedelta
from unittest.mock import patch

from django.conf import settings
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import User
from .views import verify_credentials


class AccountSecurityTests(TestCase):
    def setUp(self):
        self.now = timezone.make_aware(datetime(2026, 12, 10, 9))
        self.user = User.objects.create_user("security", email="security@example.test", password="Synthetic42", email_verified=True)

    def test_four_five_six_failures_and_exact_unlock(self):
        with patch("django.utils.timezone.now", return_value=self.now):
            for _ in range(4):
                self.assertIsNone(verify_credentials(self.user.email, "wrong")[0])
            self.user.refresh_from_db()
            self.assertEqual(self.user.failed_attempts, 4)
            self.assertIsNone(self.user.locked_until)
            verify_credentials(self.user.email, "wrong")
            self.user.refresh_from_db()
            locked = self.user.locked_until
            self.assertEqual(locked, self.now + timedelta(minutes=15))
            verify_credentials(self.user.email, "wrong")
            self.user.refresh_from_db()
            self.assertEqual(self.user.failed_attempts, 5)
            self.assertEqual(self.user.locked_until, locked)
        with patch("django.utils.timezone.now", return_value=locked - timedelta(seconds=1)):
            self.assertIsNone(verify_credentials(self.user.email, "Synthetic42")[0])
        with patch("django.utils.timezone.now", return_value=locked):
            self.assertEqual(verify_credentials(self.user.email, "Synthetic42")[0], self.user)
        self.user.refresh_from_db()
        self.assertEqual(self.user.failed_attempts, 0)
        self.assertIsNone(self.user.locked_until)

    def test_success_resets_consecutive_failures(self):
        verify_credentials(self.user.email, "wrong")
        verify_credentials(self.user.email.upper(), "Synthetic42")
        self.user.refresh_from_db()
        self.assertEqual(self.user.failed_attempts, 0)

    def test_inactive_and_unknown_accounts_cannot_login(self):
        self.user.is_active = False
        self.user.save()
        for email in [self.user.email, "missing@example.test", "' OR 1=1 --@example.test"]:
            self.assertIsNone(verify_credentials(email, "Synthetic42")[0])

    def test_registration_rejects_external_and_duplicate_email(self):
        data = {"first_name": "Sentetik", "last_name": "Öğrenci", "password": "Synthetic42"}
        response = self.client.post(reverse("register"), data | {"email": "synthetic@example.test"})
        self.assertIn("email", response.context["form"].errors)
        email = f"new@{settings.STUDENT_EMAIL_DOMAIN}"
        self.assertRedirects(self.client.post(reverse("register"), data | {"email": email}), reverse("verification_waiting"))
        response = self.client.post(reverse("register"), data | {"email": email.upper()})
        self.assertIn("email", response.context["form"].errors)
        user = User.objects.get(email=email)
        self.assertEqual(user.role, User.Role.STUDENT)
        self.assertTrue(user.check_password(data["password"]))
        self.assertTrue(user.password.startswith("pbkdf2_sha256$"))

    def test_role_home_and_student_admin_warning(self):
        for role, target in [(User.Role.STUDENT, "rooms"), (User.Role.ACADEMIC, "academic_panel")]:
            self.user.role = role
            self.user.save()
            response = self.client.post(reverse("login"), {"email": self.user.email, "password": "Synthetic42"})
            self.assertRedirects(response, reverse(target))
            self.client.logout()
        self.user.role = User.Role.STUDENT
        self.user.save()
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(reverse("admin:index")).status_code, 403)

    def test_superuser_is_created_with_admin_role(self):
        admin = User.objects.create_superuser("security-admin", email="security-admin@example.test")
        self.assertEqual(admin.role, User.Role.ADMIN)

    def test_csrf_logout_and_session_rotation(self):
        client = Client(enforce_csrf_checks=True)
        client.get(reverse("login"))
        token = client.cookies["csrftoken"].value
        self.assertEqual(client.post(reverse("login"), {"email": self.user.email, "password": "Synthetic42"}).status_code, 403)
        response = client.post(reverse("login"), {"email": self.user.email, "password": "Synthetic42", "csrfmiddlewaretoken": token})
        self.assertEqual(response.status_code, 302)
        self.assertNotEqual(client.cookies["csrftoken"].value, token)
        self.assertEqual(client.get(reverse("logout")).status_code, 405)
        self.assertEqual(client.post(reverse("logout")).status_code, 403)
        client.post(reverse("logout"), {"csrfmiddlewaretoken": client.cookies["csrftoken"].value})
        self.assertNotIn("_auth_user_id", client.session)

    def test_anonymous_protected_pages_redirect_to_login(self):
        for name in ["rooms", "history", "academics", "appointment_history", "academic_panel", "block_add"]:
            self.assertEqual(self.client.get(reverse(name)).status_code, 302)

    def test_role_matrix_blocks_foreign_read_and_write_actions(self):
        from apps.rooms.models import Faculty, Room
        faculty = Faculty.objects.create(name="Yetki Fakültesi")
        room = Room.objects.create(faculty=faculty, name="Yetki Odası", capacity=2)
        for role, staff, blocked in [
            (User.Role.STUDENT, False, [("academic_panel", []), ("block_add", []), ("block_edit", [1]),
                                       ("block_remove", [1]), ("appointment_decide", [1, "approve"]), ("admin:index", [])]),
            (User.Role.ACADEMIC, False, [("rooms", []), ("schedule", [room.pk]), ("history", []), ("cancel", [1]),
                                        ("academics", []), ("appointment_history", []), ("appointment_cancel", [1])]),
            (User.Role.ADMIN, True, [("rooms", []), ("schedule", [room.pk]), ("academic_panel", []), ("block_add", [])]),
        ]:
            self.user.role, self.user.is_staff = role, staff
            self.user.save()
            self.client.force_login(self.user)
            for name, args in blocked:
                with self.subTest(role=role, name=name):
                    response = self.client.post(reverse(name, args=args))
                    self.assertEqual(response.status_code, 403)

    @override_settings(DEBUG=False)
    def test_csrf_failure_is_turkish_without_technical_details(self):
        response = Client(enforce_csrf_checks=True).post(reverse("logout"))
        self.assertContains(response, "İşlem doğrulanamadı", status_code=403)
        self.assertNotContains(response, "CSRF verification failed", status_code=403)
