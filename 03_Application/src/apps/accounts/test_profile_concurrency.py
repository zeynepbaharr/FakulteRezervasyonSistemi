from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from unittest import skipUnless

from django.db import close_old_connections, connection, connections
from django.test import Client, TransactionTestCase
from django.urls import reverse

from .models import User


@skipUnless(connection.vendor == "postgresql", "Şifre değişikliği yarış testi PostgreSQL gerektirir.")
class ProfilePasswordRaceTests(TransactionTestCase):
    def test_same_old_password_cannot_authorize_two_concurrent_changes(self):
        user = User.objects.create_user("password-race", email="password-race@example.test", password="CurrentPass42")
        clients = [Client(), Client()]
        for client in clients:
            client.force_login(user)
        start = Barrier(2)

        def change(index):
            close_old_connections()
            try:
                start.wait(timeout=10)
                password = ["FirstPass42", "SecondPass42"][index]
                response = clients[index].post(reverse("profile"), {"action": "change_password", "old_password": "CurrentPass42",
                    "new_password1": password, "new_password2": password})
                return response.status_code == 302 and response.url == reverse("profile")
            finally:
                connections.close_all()

        with ThreadPoolExecutor(max_workers=2) as executor:
            outcomes = list(executor.map(change, [0, 1]))
        self.assertEqual(outcomes.count(True), 1)
        user.refresh_from_db()
        self.assertEqual(sum(user.check_password(p) for p in ["FirstPass42", "SecondPass42"]), 1)
