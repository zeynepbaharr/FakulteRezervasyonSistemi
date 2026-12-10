from datetime import time, timedelta

from django.core.exceptions import PermissionDenied, ValidationError
from django.test import TestCase
from django.utils import timezone

from apps.accounts.models import User
from .models import Appointment
from .services import request_appointment, save_block


class ServiceGuardTests(TestCase):
    def setUp(self):
        self.academic = User.objects.create_user("guard-academic", email="guard-academic@example.test", role=User.Role.ACADEMIC, email_verified=True)
        self.student = User.objects.create_user("guard-student", email="guard-student@example.test", email_verified=True)
        self.day = timezone.localdate() + timedelta(days=1)
        self.block = save_block(self.academic, self.day, time(14), time(15))

    def test_service_rejects_topic_boundaries_without_form(self):
        for length in [0, 9, 201]:
            with self.subTest(length=length), self.assertRaises(ValidationError):
                request_appointment(self.student, self.block.pk, self.block.starts_at, "a" * length)
        self.assertFalse(Appointment.objects.exists())

    def test_service_rechecks_student_role_and_activation(self):
        for changes in [{"is_active": False}, {"role": User.Role.ACADEMIC}, {"role": User.Role.ADMIN}]:
            User.objects.filter(pk=self.student.pk).update(is_active=True, role=User.Role.STUDENT)
            User.objects.filter(pk=self.student.pk).update(**changes)
            with self.subTest(changes=changes), self.assertRaises(PermissionDenied):
                request_appointment(self.student, self.block.pk, self.block.starts_at, "Geçerli görüşme konusu")
        self.assertFalse(Appointment.objects.exists())

    def test_inactive_academic_cannot_modify_blocks(self):
        User.objects.filter(pk=self.academic.pk).update(is_active=False)
        with self.assertRaises(PermissionDenied):
            save_block(self.academic, self.day, time(15), time(16))
