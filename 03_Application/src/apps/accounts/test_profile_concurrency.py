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
        user = User.objects.create_user("password-race", email="password-race@example.test", password="CurrentPass42", email_verified=True)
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


@skipUnless(connection.vendor == "postgresql", "Doğrulama yarışları PostgreSQL gerektirir.")
class VerificationRaceTests(TransactionTestCase):
    def test_two_confirmations_consume_once(self):
        import re
        from django.core import mail
        from django.test import override_settings
        from .verification import send_verification, consume
        with override_settings(DEBUG=True, EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend', PUBLIC_APP_URL='https://campus.example.test'):
            user=User.objects.create_user('verify-race',email='verify-race@example.test',password='SyntheticPass42')
            send_verification(user.pk,'race-ip')
            token=re.search(r'eposta-dogrula/#(\S+)',mail.outbox[-1].body)[1]
            barrier=Barrier(2)
            def confirm(index):
                close_old_connections()
                try:
                    barrier.wait(timeout=10)
                    return 'adresiniz doğrulandı' in consume(token, f"OwnerChosen{index}42")
                finally:
                    connections.close_all()
            with ThreadPoolExecutor(max_workers=2) as executor:
                self.assertEqual(list(executor.map(confirm,[0,1])).count(True),1)

    def test_two_resends_respect_account_cooldown(self):
        from django.test import override_settings
        from .verification import send_verification
        with override_settings(DEBUG=True, EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend', PUBLIC_APP_URL='https://campus.example.test'):
            user=User.objects.create_user('send-race',email='send-race@example.test')
            barrier=Barrier(2)
            def send(index):
                close_old_connections()
                try:
                    barrier.wait(timeout=10)
                    return send_verification(user.pk,f'ip-{index}')
                finally:
                    connections.close_all()
            with ThreadPoolExecutor(max_workers=2) as executor:
                self.assertEqual(list(executor.map(send,[0,1])).count(True),1)
