import re
import time
from datetime import timedelta
from unittest.mock import patch
from django.test import TestCase, Client, override_settings
from django.core import mail
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.urls import reverse
from django.utils import timezone
from .models import User
from .verification import send_verification, consume
from .permissions import lock_role


@override_settings(DEBUG=True, EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend', PUBLIC_APP_URL='https://campus.example.test')
class EmailVerificationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('verify-fixture', email='student@example.test', password='SyntheticPass42')

    def send(self, ip='127.0.0.1'):
        self.assertTrue(send_verification(self.user.pk, ip))
        return re.search(r'eposta-dogrula/#(\S+)', mail.outbox[-1].body)[1]

    def test_registration_creates_unverified_account_and_both_email_parts(self):
        from django.conf import settings
        response = self.client.post(reverse('register'), {'first_name':'Sentetik', 'last_name':'Öğrenci', 'email':f' New@{settings.STUDENT_EMAIL_DOMAIN.upper()} ', 'password':'SyntheticPass42'})
        self.assertRedirects(response, reverse('verification_waiting'))
        user = User.objects.get(first_name='Sentetik')
        self.assertFalse(user.email_verified)
        self.assertEqual(mail.outbox[-1].to,[user.email])
        self.assertTrue(mail.outbox[-1].alternatives)

    def test_success_replay_and_hash_storage(self):
        token=self.send()
        self.user.refresh_from_db()
        self.assertEqual(len(self.user.verification_digest),64)
        self.assertIn('doğrulandı',consume(token, 'OwnerChosen42'))
        self.assertIn('daha önce',consume(token, 'OwnerChosen42'))
        self.user.refresh_from_db()
        self.assertTrue(self.user.email_verified)
        self.assertTrue(self.user.check_password('OwnerChosen42'))
        self.assertFalse(self.user.check_password('SyntheticPass42'))
        self.assertEqual(self.user.verification_digest,'')

    def test_invalid_tampered_and_expired_tokens(self):
        token=self.send()
        for bad in ['', 'invalid', token+'x']:
            self.assertIn('geçersiz',consume(bad, 'OwnerChosen42'))
        with patch('django.core.signing.time.time',return_value=time.time()+86401):
            self.assertIn('süresi doldu',consume(token, 'OwnerChosen42'))
        self.user.refresh_from_db()
        self.assertFalse(self.user.email_verified)

    def test_resend_cooldown_and_invalidates_previous_link(self):
        old=self.send()
        self.assertFalse(send_verification(self.user.pk,'other-ip'))
        with patch('django.utils.timezone.now',return_value=timezone.now()+timedelta(seconds=60)):
            new=self.send()
        self.assertIn('geçersiz',consume(old, 'OwnerChosen42'))
        self.assertIn('doğrulandı',consume(new, 'OwnerChosen42'))

    def test_email_change_invalidates_link(self):
        token=self.send()
        User.objects.filter(pk=self.user.pk).update(email='changed@example.test')
        self.assertIn('geçersiz',consume(token, 'OwnerChosen42'))

    def test_other_account_is_not_verified(self):
        other=User.objects.create_user('other-verify',email='other@example.test')
        consume(self.send(), 'OwnerChosen42')
        other.refresh_from_db()
        self.assertFalse(other.email_verified)

    def test_inactive_and_locked_account_state_is_preserved(self):
        token=self.send()
        locked=timezone.now()+timedelta(minutes=15)
        User.objects.filter(pk=self.user.pk).update(is_active=False,failed_attempts=5,locked_until=locked)
        consume(token, 'OwnerChosen42')
        self.user.refresh_from_db()
        self.assertFalse(self.user.is_active)
        self.assertEqual(self.user.failed_attempts,5)
        self.assertEqual(self.user.locked_until,locked)

    def test_delivery_failure_does_not_verify_or_leak_exception(self):
        with patch('django.core.mail.EmailMultiAlternatives.send',side_effect=OSError('Synthetic failure')):
            self.assertFalse(send_verification(self.user.pk,'127.0.0.1'))
        self.user.refresh_from_db()
        self.assertFalse(self.user.email_verified)
        self.assertEqual(self.user.verification_digest,'')

    @override_settings(VERIFICATION_IP_LIMIT=1)
    def test_ip_limit_includes_unknown_attempts(self):
        self.assertFalse(send_verification(None,'rate-ip'))
        self.assertFalse(send_verification(self.user.pk,'rate-ip'))
        self.assertFalse(mail.outbox)

    @override_settings(VERIFICATION_ACCOUNT_LIMIT=1)
    def test_account_limit_survives_ip_rotation(self):
        self.send()
        with patch('django.utils.timezone.now',return_value=timezone.now()+timedelta(seconds=61)):
            self.assertFalse(send_verification(self.user.pk,'rotated-ip'))

    def test_unverified_session_and_service_are_blocked(self):
        self.client.force_login(self.user)
        for name in ['rooms','academics','history','appointment_history','profile']:
            self.assertRedirects(self.client.get(reverse(name)),reverse('verification_waiting'))
        with transaction.atomic(), self.assertRaises(PermissionDenied):
            lock_role(self.user.pk,User.Role.STUDENT)

    def test_csrf_and_get_do_not_consume_token(self):
        token=self.send()
        self.client.get(reverse('verify_email'))
        csrf=Client(enforce_csrf_checks=True)
        self.assertEqual(csrf.post(reverse('verify_email'),{'token':token}).status_code,403)
        self.user.refresh_from_db()
        self.assertFalse(self.user.email_verified)

    def test_host_header_cannot_control_link(self):
        self.send()
        self.assertTrue(mail.outbox[-1].body.find('https://campus.example.test/')>=0)
        self.assertFalse('testserver' in mail.outbox[-1].body)

    @override_settings(DEBUG=False)
    def test_production_rejects_local_mail_sink(self):
        self.assertFalse(send_verification(self.user.pk,'127.0.0.1'))
        self.assertFalse(mail.outbox)

    def test_resend_cannot_target_another_person_from_anonymous_or_own_session(self):
        self.client.post(reverse('verification_waiting'),{'email':self.user.email})
        self.assertFalse(mail.outbox)
        another=User.objects.create_user('resend-other',email='resend-other@example.test')
        self.client.force_login(another)
        self.client.post(reverse('verification_waiting'),{'email':self.user.email})
        self.assertFalse(mail.outbox)

    def test_private_local_mail_sink_permissions(self):
        import tempfile
        import stat
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory, override_settings(EMAIL_BACKEND='apps.accounts.mailbox.EmailBackend',EMAIL_FILE_PATH=directory):
            self.assertTrue(send_verification(self.user.pk,'private-local-ip'))
            files=list(Path(directory).iterdir())
            self.assertEqual(len(files),1)
            import os
            import subprocess
            if os.name == "nt":
                result = subprocess.check_output(
                    ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                     '$acl = [System.IO.Directory]::GetAccessControl($env:CAMPUS_MAIL_ACL_PATH); '
                     '$sid = [System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value; '
                     '$rules = $acl.GetAccessRules($true, $true, [System.Security.Principal.SecurityIdentifier]); '
                     '$acl.AreAccessRulesProtected -and @($rules).Count -eq 1 -and $rules[0].IdentityReference.Value -eq $sid'],
                    env={**os.environ, "CAMPUS_MAIL_ACL_PATH": directory},
                    text=True,
                )
                self.assertEqual(result.strip(), "True")
            else:
                self.assertEqual(stat.S_IMODE(files[0].stat().st_mode), 0o600)

    def test_verification_expires_preproof_session_and_does_not_bypass_login_lock(self):
        self.client.force_login(self.user)
        token=self.send()
        locked=timezone.now()+timedelta(minutes=15)
        User.objects.filter(pk=self.user.pk).update(failed_attempts=5,locked_until=locked)
        consume(token, 'OwnerChosen42')
        response=self.client.get(reverse('rooms'))
        self.assertEqual(response.status_code,302)
        self.assertIn(reverse('login'),response.url)
        response=self.client.post(reverse('login'),{'email':self.user.email,'password':'OwnerChosen42'})
        self.assertEqual(response.status_code,200)
        self.assertNotIn('_auth_user_id',self.client.session)
        self.user.refresh_from_db()
        self.assertEqual(self.user.locked_until,locked)

    def test_verification_requires_a_password_different_from_registration(self):
        token = self.send()
        response = self.client.post(reverse("verify_email"), {
            "token": token, "password": "SyntheticPass42", "password_confirm": "SyntheticPass42",
        })
        self.assertContains(response, "farklı bir şifre seçin")
        self.user.refresh_from_db()
        self.assertFalse(self.user.email_verified)
        self.assertTrue(self.user.verification_digest)
