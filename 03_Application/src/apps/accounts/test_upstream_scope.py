from unittest import skip
from django.test import TestCase
from django.urls import reverse
from django.core import mail
import re
from .models import User


class UpstreamOutOfScopeTests(TestCase):
    @skip("İşveren Tablo 2 ve entegrasyon talebi: e-posta ile şifre sıfırlama kapsam dışı; özgün Zeynep testi korunuyor.")
    def test_password_reset_requires_email_link_and_changes_password(self):
        student = User.objects.create_user(
            "reset-user", email="reset@example.test", password="OldPassword42",
         email_verified=True)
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

    @skip("İşveren Tablo 2 ve entegrasyon talebi: e-posta ile şifre sıfırlama kapsam dışı; özgün Zeynep testi korunuyor.")
    def test_inactive_account_password_reset_shows_same_message_without_email(self):
        student = User.objects.create_user(
            "disabled-user", email="disabled@example.test", password="OldPassword42", is_active=False,
         email_verified=True)
        response = self.client.post(reverse("password_reset"), {"email": student.email})
        self.assertRedirects(response, reverse("password_reset_done"))
        self.assertFalse(mail.outbox)

    @skip("FR-16 yalnızca akademisyen oluşturmayı tanımlar; panelden tam yetkili yönetici açma işveren kararı bekliyor.")
    def test_superuser_can_create_another_administrator(self):
        response = self.client.post(reverse("admin:accounts_user_add"), {
            "username": "second-admin", "email": "second-admin@example.test",
            "first_name": "Örnek", "last_name": "Yönetici", "account_role": User.Role.ADMIN,
            "password1": "ExamplePass42!", "password2": "ExamplePass42!", "_save": "Kaydet",
        })
        self.assertEqual(response.status_code, 302)
        account = User.objects.get(username="second-admin")
        self.assertEqual(account.role, User.Role.ADMIN)
        self.assertTrue(account.is_staff and account.is_superuser)
