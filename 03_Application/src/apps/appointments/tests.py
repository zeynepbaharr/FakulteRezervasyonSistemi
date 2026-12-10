from datetime import timedelta
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from apps.rooms.models import Faculty
from .models import Appointment, OfficeBlock


class AppointmentFlowTests(TestCase):
    def setUp(self):
        self.faculty = Faculty.objects.create(name="Örnek Fakülte")
        self.academic = self.make_user("hoca", User.Role.ACADEMIC)
        self.student = self.make_user("ogrenci", User.Role.STUDENT)
        self.day = timezone.localdate() + timedelta(days=1)
        self.block_data = {"day": self.day.isoformat(), "start": "14:00", "end": "15:00"}
        self.client.force_login(self.academic)
        response = self.client.post(reverse("block_add"), self.block_data)
        self.assertRedirects(response, reverse("academic_panel"))
        self.block = OfficeBlock.objects.get()

    def make_user(self, name, role):
        return User.objects.create_user(
            username=name, email=f"{name}@example.test", role=role, faculty=self.faculty,
         email_verified=True)

    def book(self, start=None, topic="Proje değerlendirmesi"):
        self.client.force_login(self.student)
        stamp = int((start or self.block.starts_at).timestamp())
        return self.client.post(reverse("appointment_book", args=[self.block.pk, stamp]), {"topic": topic})

    def test_available_slots_and_approval(self):
        self.client.force_login(self.student)
        self.assertContains(self.client.get(reverse("academics")), self.academic.email)
        response = self.client.get(reverse("availability", args=[self.academic.pk]))
        self.assertContains(response, "Talep et", count=3)
        self.assertRedirects(self.book(), reverse("appointment_history"))
        item = Appointment.objects.get()
        self.client.force_login(self.academic)
        result = self.client.post(reverse("appointment_decide", args=[item.pk, "approve"]))
        self.assertRedirects(result, reverse("academic_panel"))
        item.refresh_from_db()
        self.assertEqual(item.status, Appointment.Status.APPROVED)

    def test_same_day_limit_and_cancellation(self):
        self.book()
        item = Appointment.objects.get()
        response = self.book(self.block.starts_at + timedelta(minutes=20))
        self.assertContains(response, "aynı gün için aktif bir randevunuz var")
        result = self.client.post(reverse("appointment_cancel", args=[item.pk]))
        self.assertRedirects(result, reverse("appointment_history"))
        self.assertRedirects(self.book(), reverse("appointment_history"))
        item.refresh_from_db()
        self.assertEqual(item.status, Appointment.Status.CANCELLED)

    def test_removing_block_cancels_appointments_and_preserves_history(self):
        self.book()
        self.client.force_login(self.academic)
        result = self.client.post(reverse("block_remove", args=[self.block.pk]))
        self.assertRedirects(result, reverse("academic_panel"))
        self.assertEqual(Appointment.objects.get().status, Appointment.Status.CANCELLED)
        self.block.refresh_from_db()
        self.assertTrue(self.block.removed)
        self.client.force_login(self.student)
        self.assertContains(self.client.get(reverse("appointment_history")), "İptal edildi")

    def test_edit_cannot_remove_a_booked_slot(self):
        self.book()
        self.client.force_login(self.academic)
        response = self.client.post(reverse("block_edit", args=[self.block.pk]), {
            **self.block_data, "start": "14:20",
        })
        self.assertContains(response, "mevcut bir randevunun dilimini kaldırıyor")

    def test_other_academic_cannot_decide(self):
        self.book()
        item = Appointment.objects.get()
        self.client.force_login(self.make_user("baska", User.Role.ACADEMIC))
        result = self.client.post(reverse("appointment_decide", args=[item.pk, "reject"]))
        self.assertEqual(result.status_code, 404)
        item.refresh_from_db()
        self.assertEqual(item.status, Appointment.Status.PENDING)

    def test_office_block_overlap_and_topic_length(self):
        response = self.client.post(reverse("block_add"), {**self.block_data, "start": "14:20"})
        self.assertContains(response, "mevcut bir blokla çakışıyor")
        self.assertEqual(OfficeBlock.objects.count(), 1)
        self.assertEqual(self.book(topic="Kısa").status_code, 200)
        self.assertFalse(Appointment.objects.exists())

    def test_approved_appointment_can_be_cancelled_and_slot_reopens(self):
        self.assertRedirects(self.book(), reverse("appointment_history"))
        appointment = Appointment.objects.get()
        availability_url = reverse("availability", args=[self.academic.pk])
        slot_url = reverse("appointment_book", args=[self.block.pk, int(appointment.starts_at.timestamp())])

        self.client.force_login(self.academic)
        pending_panel = self.client.get(reverse("academic_panel"))
        self.assertEqual(list(pending_panel.context["pending"]), [appointment])
        self.assertEqual(list(pending_panel.context["history"]), [])
        approval = self.client.post(reverse("appointment_decide", args=[appointment.pk, "approve"]))
        self.assertRedirects(approval, reverse("academic_panel"))
        panel = self.client.get(reverse("academic_panel"))
        self.assertEqual(list(panel.context["pending"]), [])
        self.assertEqual(list(panel.context["history"]), [appointment])

        self.client.force_login(self.student)
        self.assertNotContains(self.client.get(availability_url), f'href="{slot_url}"')
        with patch("django.utils.timezone.now", return_value=appointment.starts_at - timedelta(hours=2)):
            result = self.client.post(reverse("appointment_cancel", args=[appointment.pk]))
        self.assertRedirects(result, reverse("appointment_history"))
        appointment.refresh_from_db()
        self.assertEqual(appointment.status, Appointment.Status.CANCELLED)
        self.assertContains(self.client.get(availability_url), f'href="{slot_url}"')
