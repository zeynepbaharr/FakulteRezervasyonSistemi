from django.test import TestCase
from django.urls import reverse
from apps.accounts.models import User


class UpstreamAdministratorBoundaryTests(TestCase):
    def setUp(self):
        self.student = User.objects.create_user("upstream-student", email="upstream-student@example.test", email_verified=True)

    def test_student_cannot_create_administrator(self):
        self.client.force_login(self.student)
        response = self.client.post(reverse("admin:accounts_user_add"), {
            "username": "blocked-admin", "account_role": User.Role.ADMIN,
        })
        self.assertEqual(response.status_code, 403)
        self.assertFalse(User.objects.filter(username="blocked-admin").exists())
