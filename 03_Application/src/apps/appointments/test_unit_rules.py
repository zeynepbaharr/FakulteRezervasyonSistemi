from datetime import datetime, timedelta
from unittest.mock import patch

from django.conf import settings
from django.core.exceptions import ValidationError
from django.test import SimpleTestCase
from django.utils import timezone

from apps.accounts.forms import Registration, StudentProfileForm
from apps.appointments.forms import AppointmentForm
from apps.appointments.models import OfficeBlock
from apps.appointments.services import slots
from apps.rooms.services import slot_time, validate_day
from apps.rooms.views import DayForm


class RegistrationRules(SimpleTestCase):
    def form(self, password):
        form = StudentProfileForm()
        form.cleaned_data = {"password": password}
        return form

    def test_password_below_minimum(self):
        with self.assertRaises(ValidationError):
            self.form("Abcd123").clean_password()

    def test_password_at_minimum(self):
        self.assertEqual(self.form("Abcde123").clean_password(), "Abcde123")

    def test_password_at_maximum(self):
        password = "A" * 19 + "1"
        self.assertEqual(self.form(password).clean_password(), password)

    def test_password_above_maximum(self):
        with self.assertRaises(ValidationError):
            self.form("A" * 20 + "1").clean_password()

    def test_password_requires_digit(self):
        with self.assertRaises(ValidationError):
            self.form("abcdefgh").clean_password()

    def test_password_requires_letter(self):
        with self.assertRaises(ValidationError):
            self.form("12345678").clean_password()

    def test_domain_lookalike_is_rejected(self):
        form = Registration()
        form.cleaned_data = {"email": f"test@{settings.STUDENT_EMAIL_DOMAIN}.example.test"}
        with self.assertRaises(ValidationError):
            form.clean_email()


class AppointmentRules(SimpleTestCase):
    def test_nine_character_topic_is_rejected(self):
        self.assertFalse(AppointmentForm({"topic": "a" * 9}).is_valid())

    def test_ten_character_topic_is_valid(self):
        self.assertTrue(AppointmentForm({"topic": "a" * 10}).is_valid())

    def test_two_hundred_character_topic_is_valid(self):
        self.assertTrue(AppointmentForm({"topic": "a" * 200}).is_valid())

    def test_two_hundred_and_one_character_topic_is_rejected(self):
        self.assertFalse(AppointmentForm({"topic": "a" * 201}).is_valid())

    def test_hour_block_has_three_ordered_slots(self):
        start = timezone.make_aware(datetime(2026, 12, 10, 14))
        block = OfficeBlock(starts_at=start, ends_at=start + timedelta(hours=1))
        self.assertEqual(slots(block), [start + timedelta(minutes=n) for n in (0, 20, 40)])


class CalendarRules(SimpleTestCase):
    def setUp(self):
        self.today = datetime(2026, 12, 10).date()
        mock = patch("django.utils.timezone.localdate", return_value=self.today)
        mock.start()
        self.addCleanup(mock.stop)

    def test_today_is_valid(self):
        validate_day(self.today)

    def test_inclusive_seventh_day_is_valid(self):
        validate_day(self.today + timedelta(days=7))

    def test_eighth_day_is_invalid(self):
        with self.assertRaises(ValidationError):
            validate_day(self.today + timedelta(days=8))

    def test_past_day_is_invalid(self):
        with self.assertRaises(ValidationError):
            validate_day(self.today - timedelta(days=1))

    def test_date_widget_exposes_seven_day_range(self):
        attrs = DayForm().fields["day"].widget.attrs
        self.assertEqual(attrs["min"], self.today.isoformat())
        self.assertEqual(attrs["max"], (self.today + timedelta(days=7)).isoformat())

    def test_slot_uses_istanbul_time(self):
        start = slot_time(self.today, 8)
        self.assertEqual(start.hour, 8)
        self.assertEqual(start.utcoffset(), timedelta(hours=3))

