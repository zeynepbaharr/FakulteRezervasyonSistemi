import os
from io import StringIO
from unittest.mock import patch
from django.conf import settings
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase, override_settings
from apps.accounts.models import User
from apps.rooms.models import Room, Reservation
from apps.appointments.models import Appointment


class DemoSeedTests(TestCase):
    def seed(self):
        with override_settings(DEBUG=True), patch.dict(settings.DATABASES['default'], {'ENGINE': 'django.db.backends.sqlite3', 'NAME': '/private/tmp/campus-demo-test.sqlite3'}), patch.dict(os.environ, {'CAMPUS_DEMO_PASSWORD': 'FictionalSeed42'}):
            call_command('seed_demo', stdout=StringIO())

    def test_repeat_keeps_counts_passwords_and_states(self):
        self.seed()
        before = (User.objects.count(), Room.objects.count(), Reservation.objects.count(), Appointment.objects.count(), list(User.objects.values_list('password', flat=True)))
        self.seed()
        self.assertEqual(before, (User.objects.count(), Room.objects.count(), Reservation.objects.count(), Appointment.objects.count(), list(User.objects.values_list('password', flat=True))))
        self.assertEqual(before[:4], (9, 6, 4, 4))
        self.assertEqual(set(Appointment.objects.values_list('status', flat=True)), {'pending', 'approved', 'rejected'})

    def test_existing_non_demo_user_blocks_every_write(self):
        User.objects.create_user('existing', email='existing@example.test')
        with self.assertRaises(CommandError):
            self.seed()
        self.assertEqual(Room.objects.count(), 0)
        self.assertEqual(User.objects.count(), 1)

    def test_production_mode_refused(self):
        with override_settings(DEBUG=False), self.assertRaises(CommandError):
            call_command('seed_demo', stdout=StringIO())
