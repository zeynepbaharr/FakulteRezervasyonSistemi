from django.test import Client, TestCase
from django.urls import reverse

from .models import User


class ProfileTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="profile-test", email="profile@example.test", password="OldPassword42",
         email_verified=True)
        self.profile = reverse("profile")

    def test_profile_requires_login(self):
        self.assertRedirects(self.client.get(self.profile), f"{reverse('login')}?next={self.profile}")

    def test_student_can_change_only_own_name(self):
        self.client.force_login(self.user)
        response = self.client.post(self.profile, {
            "action": "update_profile", "first_name": "Örnek", "last_name": "Kullanıcı",
            "email": "other@example.test", "role": User.Role.ADMIN,
        })
        self.assertRedirects(response, self.profile)
        self.user.refresh_from_db()
        self.assertEqual(self.user.get_full_name(), "Örnek Kullanıcı")
        self.assertEqual(self.user.email, "profile@example.test")
        self.assertEqual(self.user.role, User.Role.STUDENT)

    def test_wrong_current_password_leaves_password_unchanged(self):
        self.client.force_login(self.user)
        response = self.client.post(self.profile, {
            "action": "change_password", "old_password": "WrongPassword42",
            "new_password1": "NewPassword42", "new_password2": "NewPassword42",
        })
        self.assertFalse(response.context["password_form"].is_valid())
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("OldPassword42"))

    def test_new_password_must_meet_campus_rules(self):
        self.client.force_login(self.user)
        response = self.client.post(self.profile, {
            "action": "change_password", "old_password": "OldPassword42",
            "new_password1": "onlyletters", "new_password2": "onlyletters",
        })
        self.assertIn("new_password2", response.context["password_form"].errors)
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("OldPassword42"))

    def test_password_change_keeps_current_session_and_expires_other_sessions(self):
        self.client.force_login(self.user)
        other = Client()
        other.force_login(self.user)
        response = self.client.post(self.profile, {
            "action": "change_password", "old_password": "OldPassword42",
            "new_password1": "NewPassword42", "new_password2": "NewPassword42",
        })
        self.assertRedirects(response, self.profile)
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("NewPassword42"))
        self.assertEqual(self.client.get(self.profile).status_code, 200)
        self.assertRedirects(other.get(self.profile), f"{reverse('login')}?next={self.profile}")

    def test_academic_and_admin_can_open_profile(self):
        academic = User.objects.create_user(
            username="profile-academic", email="profile-academic@example.test", role=User.Role.ACADEMIC,
         email_verified=True)
        admin = User.objects.create_superuser("profile-admin", email="profile-admin@example.test")
        for user, label in [(academic, "Akademisyen"), (admin, "Yönetici")]:
            with self.subTest(label=label):
                self.client.force_login(user)
                self.assertContains(self.client.get(self.profile), f"<dd>{label}</dd>", html=True)


class TechnicalMaintenanceAccessTests(TestCase):
    def test_group_maintenance_requires_superuser_even_with_model_permission(self):
        from django.contrib.auth.models import Permission
        manager = User.objects.create_user("ui-manager", role=User.Role.ADMIN, is_staff=True)
        manager.user_permissions.add(*Permission.objects.filter(content_type__app_label="auth", content_type__model="group"))
        self.client.force_login(manager)
        self.assertEqual(self.client.get(reverse("admin:auth_group_changelist")).status_code, 403)
        self.assertEqual(self.client.get(reverse("admin:auth_group_add")).status_code, 403)
        maintainer = User.objects.create_superuser("ui-maintainer", email="maintainer@example.test")
        self.client.force_login(maintainer)
        self.assertEqual(self.client.get(reverse("admin:auth_group_changelist")).status_code, 200)
