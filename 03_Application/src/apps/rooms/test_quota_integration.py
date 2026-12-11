from datetime import datetime, timedelta
from unittest.mock import patch

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from apps.accounts.models import User
from .models import Faculty, Reservation, Room
from .services import archive_room, daily_slots, reserve, slot_time, sync_completed


class QuotaAndOccupancyTests(TestCase):
    def setUp(self):
        self.now = timezone.make_aware(datetime(2026, 12, 10, 10, 30))
        clock = patch("django.utils.timezone.now", return_value=self.now)
        clock.start()
        self.addCleanup(clock.stop)
        self.day = timezone.localdate()
        faculty = Faculty.objects.create(name="Kota Fakültesi")
        self.room = Room.objects.create(faculty=faculty, name="Kota Odası", capacity=6)
        self.other_room = Room.objects.create(faculty=faculty, name="Diğer Oda", capacity=6)
        self.student = User.objects.create_user("quota-student", email="quota-student@example.test", email_verified=True)

    def running(self):
        with patch("django.utils.timezone.now", return_value=slot_time(self.day, 9)):
            return reserve(self.student.pk, self.room.pk, self.day, 10, 2, "individual", None)

    def test_started_reservation_does_not_count_toward_future_quota(self):
        running = self.running()
        for hour in [14, 15]:
            reserve(self.student.pk, self.other_room.pk, self.day, hour, 1, "individual", None)
        with self.assertRaises(ValidationError):
            reserve(self.student.pk, self.other_room.pk, self.day, 16, 1, "individual", None)
        running.refresh_from_db()
        self.assertEqual(running.status, Reservation.Status.ACTIVE)
        self.assertEqual(dict(daily_slots(self.room, self.day))[11], "Dolu")

    def test_running_reservation_keeps_its_future_hour_occupied(self):
        running = self.running()
        with self.assertRaises(ValidationError) as error:
            reserve(self.student.pk, self.room.pk, self.day, 11, 1, "individual", None)
        self.assertIn("dolu", error.exception.messages[0])
        self.assertEqual(running.slots.count(), 2)
        with self.assertRaises(ValidationError):
            archive_room(self.room.pk)

    def test_quota_boundary_one_microsecond_before_at_and_after_start(self):
        item = self.running()
        another = reserve(self.student.pk, self.other_room.pk, self.day, 14, 1, "individual", None)
        for offset, expected in [(-1, 2), (0, 1), (1, 1)]:
            now = item.starts_at + timedelta(microseconds=offset)
            count = Reservation.objects.filter(student=self.student, status="active", starts_at__gt=now).count()
            self.assertEqual(count, expected)
        self.assertEqual(another.status, "active")
        with patch("django.utils.timezone.now", return_value=item.starts_at-timedelta(microseconds=1)):
            with self.assertRaises(ValidationError):
                reserve(self.student.pk, self.other_room.pk, self.day, 15, 1, "individual", None)
        with patch("django.utils.timezone.now", return_value=item.starts_at):
            reserve(self.student.pk, self.other_room.pk, self.day, 15, 1, "individual", None)
        with patch("django.utils.timezone.now", return_value=item.starts_at+timedelta(microseconds=1)):
            with self.assertRaises(ValidationError):
                reserve(self.student.pk, self.other_room.pk, self.day, 16, 1, "individual", None)

    def test_end_boundary_completes_without_releasing_future_occupied_hours_early(self):
        item = self.running()
        sync_completed(Reservation.objects.all(), item.ends_at - timedelta(microseconds=1))
        item.refresh_from_db()
        self.assertEqual(item.status, "active")
        sync_completed(Reservation.objects.all(), item.ends_at)
        item.refresh_from_db()
        self.assertEqual(item.status, "completed")
        self.assertTrue(item.slots.exists())
        self.assertEqual(dict(daily_slots(self.room, self.day))[12], "Müsait")
