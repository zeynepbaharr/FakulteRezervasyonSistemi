from datetime import timedelta
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from .models import OfficeBlock


class BookingLinkTests(TestCase):
    def test_past_slot_does_not_offer_the_request_form(self):
        academic = User.objects.create_user(
            "link-academic", email="link-academic@example.test", role=User.Role.ACADEMIC,
         email_verified=True)
        student = User.objects.create_user("link-student", email="link-student@example.test", email_verified=True)
        self.client.force_login(student)
        now = timezone.now()
        start = now - timedelta(minutes=20)
        block = OfficeBlock.objects.create(academic=academic, starts_at=start, ends_at=now)
        url = reverse("appointment_book", args=[block.pk, int(start.timestamp())])
        with patch("django.utils.timezone.now", return_value=now):
            response = self.client.get(url, follow=True)
        self.assertRedirects(response, reverse("availability", args=[academic.pk]))
        self.assertContains(
            response,
            "Bu randevu dilimi artık geçmişte kaldı.",
        )

