from django.contrib.auth.models import Permission
from django.test import Client, TestCase
from django.urls import reverse

from apps.rooms.models import Faculty
from .models import User


class IntegratedAccountSecurityTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("integration-student", email="integration-student@example.test", password="CurrentPass42", email_verified=True)
        self.client.force_login(self.user)

    def test_profile_post_cannot_edit_another_user_or_escalate_role(self):
        other = User.objects.create_user("integration-other", email="integration-other@example.test", first_name="Korunan", email_verified=True)
        response = self.client.post(reverse("profile"), {"action": "update_profile", "first_name": "Yeni", "last_name": "Ad",
            "pk": other.pk, "email": "changed@example.test", "faculty": 999, "role": "admin", "is_staff": True, "is_superuser": True})
        self.assertRedirects(response, reverse("profile"))
        self.user.refresh_from_db()
        other.refresh_from_db()
        self.assertEqual(other.first_name, "Korunan")
        self.assertEqual(self.user.email, "integration-student@example.test")
        self.assertFalse(self.user.is_staff or self.user.is_superuser)
        self.assertEqual(self.user.role, User.Role.STUDENT)

    def test_profile_requires_csrf_and_post_action(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.user)
        self.assertEqual(client.post(reverse("profile"), {"action": "update_profile"}).status_code, 403)
        self.assertEqual(self.client.post(reverse("profile"), {"action": "change_role"}).status_code, 400)
        self.assertEqual(self.client.put(reverse("profile")).status_code, 405)

    def test_inactive_profile_session_cannot_write(self):
        User.objects.filter(pk=self.user.pk).update(is_active=False)
        response = self.client.post(reverse("profile"), {"action": "update_profile", "first_name": "Engellenmeli"})
        self.assertEqual(response.status_code, 302)
        self.user.refresh_from_db()
        self.assertNotEqual(self.user.first_name, "Engellenmeli")

    def test_password_boundaries_and_mismatch_leave_existing_password(self):
        for new_password in ["Abcd123", "A"*20+"1", "abcdefgh", "12345678"]:
            with self.subTest(password_length=len(new_password)):
                response = self.client.post(reverse("profile"), {"action": "change_password", "old_password": "CurrentPass42",
                    "new_password1": new_password, "new_password2": new_password})
                self.assertTrue(response.context["password_form"].errors)
                self.user.refresh_from_db()
                self.assertTrue(self.user.check_password("CurrentPass42"))
        response = self.client.post(reverse("profile"), {"action": "change_password", "old_password": "CurrentPass42",
            "new_password1": "ValidPass42", "new_password2": "Different42"})
        self.assertTrue(response.context["password_form"].errors)

    def test_email_verification_and_reset_have_no_routes_or_links(self):
        self.user.email_verified = False
        self.user.save(update_fields=["email_verified"])
        self.client.logout()
        self.assertRedirects(self.client.post(reverse("login"), {"email": self.user.email, "password": "CurrentPass42"}), reverse("verification_waiting"))
        for url in ["/sifremi-unuttum/", "/sifremi-unuttum/gonderildi/", "/eposta-dogrula/sentetik/", "/sifre-yenile/a/b/"]:
            self.assertEqual(self.client.get(url).status_code, 404)
        response = self.client.get(reverse("login"))
        self.assertNotContains(response, "Şifremi unuttum")
        self.assertNotContains(response, "Doğrulama e-postası")

    def test_login_role_choice_does_not_grant_authority(self):
        self.client.logout()
        response = self.client.post(reverse("login") + "?rol=admin", {
            "email": self.user.email, "password": "CurrentPass42", "role": "admin"})
        self.assertRedirects(response, reverse("rooms"))
        self.assertEqual(self.client.get(reverse("admin:index")).status_code, 403)
        self.user.refresh_from_db()
        self.assertEqual(self.user.role, User.Role.STUDENT)
        # A stray staff flag must not advertise management access or change the displayed role.
        User.objects.filter(pk=self.user.pk).update(is_staff=True)
        page = self.client.get(reverse("profile"))
        self.assertNotContains(page, 'href="/yonetim/"')
        self.assertContains(page, "Öğrenci")

    def test_password_change_accepts_exact_eight_and_twenty_character_boundaries(self):
        current = "CurrentPass42"
        for password in ["Abcd1234", "Abcdefghijklmnop1234"]:
            self.assertIn(len(password), [8, 20])
            response = self.client.post(reverse("profile"), {
                "action": "change_password", "old_password": current,
                "new_password1": password, "new_password2": password})
            self.assertRedirects(response, reverse("profile"))
            self.user.refresh_from_db()
            self.assertTrue(self.user.check_password(password))
            current = password

    def test_forged_admin_creation_is_rejected_even_for_superuser(self):
        admin = User.objects.create_superuser("integration-admin", email="integration-admin@example.test")
        self.client.force_login(admin)
        faculty = Faculty.objects.create(name="Entegrasyon Fakültesi")
        response = self.client.post(reverse("admin:accounts_user_add"), {"username": "forged-admin", "email": "forged-admin@example.test",
            "first_name": "Sentetik", "last_name": "Hesap", "faculty": faculty.pk, "account_role": "admin",
            "password1": "SyntheticPass42", "password2": "SyntheticPass42"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "yalnızca akademisyen")
        self.assertFalse(User.objects.filter(username="forged-admin").exists())

    def test_delegated_admin_cannot_promote_accounts(self):
        admin = User.objects.create_user("delegated", email="delegated@example.test", role=User.Role.ADMIN, is_staff=True, email_verified=True)
        admin.user_permissions.add(Permission.objects.get(codename="change_user", content_type__app_label="accounts"))
        self.client.force_login(admin)
        response = self.client.post(reverse("admin:accounts_user_change", args=[self.user.pk]), {
            "email": self.user.email, "first_name": "Güvenli", "last_name": "Hesap", "role": "admin",
            "is_staff": "on", "is_superuser": "on", "is_active": "on"})
        self.assertEqual(response.status_code, 302)
        self.user.refresh_from_db()
        self.assertEqual(self.user.role, User.Role.STUDENT)
        self.assertFalse(self.user.is_superuser or self.user.is_staff)

    def test_academic_faculty_cannot_be_removed_in_admin(self):
        admin = User.objects.create_superuser("faculty-editor", email="faculty-editor@example.test")
        faculty = Faculty.objects.create(name="Sentetik Fakülte")
        academic = User.objects.create_user(
            "faculty-academic", email="faculty-academic@example.test", role=User.Role.ACADEMIC, faculty=faculty,
        )
        self.client.force_login(admin)
        response = self.client.post(reverse("admin:accounts_user_change", args=[academic.pk]), {
            "email": academic.email, "first_name": "Örnek", "last_name": "Akademisyen",
            "faculty": "", "is_active": "on",
        })
        self.assertContains(response, "Akademisyen hesabı için fakülte seçin.")
        academic.refresh_from_db()
        self.assertEqual(academic.faculty, faculty)

    def test_delegated_manager_cannot_modify_privileged_accounts(self):
        owner = User.objects.create_superuser("owner-test", email="owner-test@example.test")
        manager = User.objects.create_user(
            "limited-manager", email="limited-manager@example.test", role=User.Role.ADMIN, is_staff=True,
        )
        manager.user_permissions.add(Permission.objects.get(codename="change_user", content_type__app_label="accounts"))
        self.client.force_login(manager)
        response = self.client.get(reverse("admin:accounts_user_changelist"))
        self.assertNotContains(response, owner.email)
        response = self.client.post(reverse("admin:accounts_user_change", args=[owner.pk]), {"is_active": ""})
        self.assertRedirects(response, reverse("admin:index"))
        owner.refresh_from_db()
        self.assertTrue(owner.is_active)

    def test_delegated_manager_cannot_reset_privileged_password_or_deactivate(self):
        owner = User.objects.create_superuser('protected-owner', email='protected@example.test', password='OwnerPassword42')
        manager = User.objects.create_user('delegated-password', email='delegated-password@example.test', role=User.Role.ADMIN, is_staff=True)
        manager.user_permissions.add(Permission.objects.get(codename='change_user', content_type__app_label='accounts'))
        self.client.force_login(manager)
        password_url = reverse('admin:auth_user_password_change', args=[owner.pk])
        self.assertEqual(self.client.get(password_url).status_code, 404)
        response = self.client.post(password_url, {'password1': 'ReplacedPassword42', 'password2': 'ReplacedPassword42', 'usable_password': 'true'})
        self.assertEqual(response.status_code, 404)
        self.client.post(reverse('admin:accounts_user_changelist'), {'action': 'deactivate', '_selected_action': str(owner.pk), 'index': '0'})
        owner.refresh_from_db()
        self.assertTrue(owner.check_password('OwnerPassword42'))
        self.assertTrue(owner.is_active)
