from concurrent.futures import ThreadPoolExecutor
from datetime import time, timedelta
from threading import Barrier
from unittest import skipUnless

from django.core.exceptions import ObjectDoesNotExist, PermissionDenied, ValidationError
from django.db import close_old_connections, connection, connections
from django.test import TransactionTestCase
from django.utils import timezone

from apps.accounts.models import User
from apps.accounts.views import verify_credentials
from apps.rooms.models import Faculty, Reservation, Room
from apps.rooms.services import reserve, set_room_open
from .models import Appointment, OfficeBlock
from .services import LIVE, cancel, decide, remove_block, request_appointment, save_block, slots


@skipUnless(connection.vendor == "postgresql", "Gerçek satır kilitleri için PostgreSQL gerekir.")
class TransactionRaceTests(TransactionTestCase):
    def setUp(self):
        self.day = timezone.localdate() + timedelta(days=1)
        self.academic = User.objects.create_user("race-academic", email="race-academic@example.test", role=User.Role.ACADEMIC, email_verified=True)
        self.students = [User.objects.create_user(f"race-{i}", email=f"race-{i}@example.test", email_verified=True) for i in range(3)]
        self.faculty = Faculty.objects.create(name="Yarış Fakültesi")
        self.rooms = [Room.objects.create(faculty=self.faculty, name=f"Race {i}", capacity=6) for i in range(3)]
        self.block = save_block(self.academic, self.day, time(14), time(15))

    def race(self, *actions):
        barrier = Barrier(len(actions))

        def execute(action):
            close_old_connections()
            try:
                barrier.wait(timeout=10)
                action()
                return "accepted"
            except (ValidationError, PermissionDenied, ObjectDoesNotExist):
                return "rejected"
            finally:
                connections.close_all()

        with ThreadPoolExecutor(max_workers=len(actions)) as executor:
            return list(executor.map(execute, actions))

    def request(self, student=0, start=None, block=None):
        target = block or self.block
        return request_appointment(self.students[student], target.pk, start or target.starts_at, "Eş zamanlı görüşme konusu")

    def test_competing_appointment_slot_accepts_only_one_student(self):
        self.assertCountEqual(self.race(lambda: self.request(0), lambda: self.request(1)), ["accepted", "rejected"])
        self.assertEqual(Appointment.objects.filter(status__in=LIVE).count(), 1)

    def test_same_student_daily_quota_across_different_blocks(self):
        second = save_block(self.academic, self.day, time(15), time(16))
        self.assertCountEqual(self.race(lambda: self.request(), lambda: self.request(block=second)), ["accepted", "rejected"])
        self.assertEqual(Appointment.objects.filter(student=self.students[0], status__in=LIVE).count(), 1)

    def test_three_concurrent_room_requests_respect_two_active_limit(self):
        actions = [lambda room=room: reserve(self.students[0].pk, room.pk, self.day, 10, 1, "individual", None) for room in self.rooms]
        self.assertCountEqual(self.race(*actions), ["accepted", "accepted", "rejected"])
        self.assertEqual(Reservation.objects.filter(status=Reservation.Status.ACTIVE).count(), 2)

    def test_room_closure_and_reservation_are_serialized(self):
        room = self.rooms[0]
        self.race(lambda: reserve(self.students[0].pk, room.pk, self.day, 10, 1, "individual", None), lambda: set_room_open(room.pk, False))
        room.refresh_from_db()
        self.assertFalse(room.is_open)
        self.assertFalse(Reservation.objects.filter(room=room, status=Reservation.Status.ACTIVE).exists())
        self.assertFalse(room.reservationslot_set.exists())

    def test_block_edit_and_booking_preserve_valid_live_slots(self):
        self.race(lambda: self.request(), lambda: save_block(self.academic, self.day, time(14, 20), time(15, 20), self.block.pk))
        self.block.refresh_from_db()
        for item in Appointment.objects.filter(status__in=LIVE):
            self.assertIn(item.starts_at, slots(self.block))

    def test_block_removal_and_booking_leave_no_live_appointments(self):
        self.race(lambda: self.request(), lambda: remove_block(self.academic, self.block.pk))
        self.block.refresh_from_db()
        self.assertTrue(self.block.removed)
        self.assertFalse(Appointment.objects.filter(status__in=LIVE).exists())

    def test_cancel_and_approval_cannot_restore_cancelled_appointment(self):
        item = self.request()
        self.race(lambda: cancel(self.students[0], item.pk), lambda: decide(self.academic, item.pk, "approve"))
        item.refresh_from_db()
        self.assertEqual(item.status, Appointment.Status.CANCELLED)

    def test_overlapping_blocks_created_concurrently(self):
        self.assertCountEqual(self.race(lambda: save_block(self.academic, self.day, time(10), time(11)),
                                        lambda: save_block(self.academic, self.day, time(10, 20), time(11, 20))), ["accepted", "rejected"])
        self.assertEqual(OfficeBlock.objects.count(), 2)

    def test_concurrent_fifth_login_failure_sets_one_fixed_lock(self):
        student = self.students[0]
        student.set_password("Synthetic42")
        student.failed_attempts = 4
        student.save()
        self.race(lambda: verify_credentials(student.email, "wrong"), lambda: verify_credentials(student.email, "wrong"))
        student.refresh_from_db()
        self.assertEqual(student.failed_attempts, 5)
        self.assertIsNotNone(student.locked_until)
