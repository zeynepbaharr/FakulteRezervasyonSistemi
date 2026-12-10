from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier
from unittest import skipUnless

from django.core.exceptions import ValidationError
from django.db import close_old_connections, connection, connections
from django.test import TransactionTestCase
from django.utils import timezone

from apps.accounts.models import User
from .models import Faculty, Reservation, ReservationSlot, Room
from .services import reserve


@skipUnless(connection.vendor == "postgresql", "Satır kilitleme testi PostgreSQL gerektirir.")
class ConcurrentBookingTests(TransactionTestCase):
    def test_two_students_competing_for_same_slot(self):
        faculty = Faculty.objects.create(name="Eş zamanlılık fakültesi")
        room = Room.objects.create(faculty=faculty, name="Oda", capacity=4)
        students = [
            User.objects.create_user(username=f"student-{index}", email=f"student-{index}@example.test", email_verified=True)
            for index in range(2)
        ]
        day = timezone.localdate() + timedelta(days=1)
        start = Barrier(2)

        def book(student_id):
            close_old_connections()
            try:
                start.wait(timeout=10)
                reserve(student_id, room.pk, day, 10, 2, "individual", None)
            except ValidationError as exc:
                return exc.message_dict["hour"][0]
            finally:
                connections.close_all()
            return "created"

        with ThreadPoolExecutor(max_workers=2) as executor:
            results = list(executor.map(book, [student.pk for student in students]))
        self.assertCountEqual(results, ["created", "Seçtiğiniz saatlerden en az biri dolu."])
        self.assertEqual(Reservation.objects.count(), 1)
        self.assertEqual(ReservationSlot.objects.count(), 2)

