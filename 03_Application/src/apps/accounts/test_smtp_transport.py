"""No network or real recipients: exercise Django's configured SMTP transport."""
from unittest.mock import patch
from django.test import SimpleTestCase, override_settings
from django.core.mail import send_mail
from .verification import trusted_origin


@override_settings(EMAIL_BACKEND='django.core.mail.backends.smtp.EmailBackend',
                   EMAIL_HOST='smtp.example.test', EMAIL_PORT=587,
                   EMAIL_HOST_USER='fixture-user', EMAIL_HOST_PASSWORD='fixture-secret',
                   EMAIL_USE_TLS=True, EMAIL_USE_SSL=False)
class SMTPTransportTests(SimpleTestCase):
    def test_starttls_login_and_send_use_configured_transport(self):
        with patch('django.core.mail.backends.smtp.smtplib.SMTP') as smtp:
            smtp.return_value.sendmail.return_value = {}
            self.assertEqual(send_mail('Doğrulama', 'Türkçe doğrulama iletisi',
                                       'sender@example.test', ['receiver@example.test']), 1)
            smtp.return_value.starttls.assert_called_once()
            smtp.return_value.login.assert_called_once_with('fixture-user', 'fixture-secret')
            smtp.return_value.sendmail.assert_called_once()

    @override_settings(DEBUG=False, PUBLIC_APP_URL='https://campus.example.test')
    def test_plaintext_and_conflicting_tls_are_rejected_in_production(self):
        for tls, ssl in [(False, False), (True, True)]:
            with self.settings(EMAIL_USE_TLS=tls, EMAIL_USE_SSL=ssl):
                with self.assertRaises(ValueError):
                    trusted_origin()

    @override_settings(EMAIL_USE_TLS=False, EMAIL_USE_SSL=True, EMAIL_PORT=465)
    def test_implicit_tls_transport(self):
        with patch('django.core.mail.backends.smtp.smtplib.SMTP_SSL') as smtp:
            smtp.return_value.sendmail.return_value = {}
            self.assertEqual(send_mail('Doğrulama', 'İleti', 'sender@example.test',
                                       ['receiver@example.test']), 1)
            smtp.assert_called_once()
            smtp.return_value.starttls.assert_not_called()
