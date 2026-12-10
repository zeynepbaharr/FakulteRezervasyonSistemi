import os
from datetime import timedelta

from django.utils import timezone

from apps.accounts.models import User
from apps.rooms.models import Faculty, Reservation, Room
from apps.rooms.services import slot_time

faculty = Faculty.objects.create(name="Sentetik yük fakültesi")
rooms = [Room.objects.create(faculty=faculty, name=f"Yük odası {index}", capacity=6) for index in range(30)]
students = [
    User.objects.create_user(f"load-{index}", email=f"load-{index}@example.test", password=os.environ["LOAD_PASSWORD"])
    for index in range(20)
]
today = timezone.localdate()
archived = [
    Reservation(
        room=rooms[index % len(rooms)], student=students[index % len(students)],
        starts_at=slot_time(today - timedelta(days=1 + index // 30), 10),
        ends_at=slot_time(today - timedelta(days=1 + index // 30), 11),
        people=1, status=Reservation.Status.COMPLETED,
    )
    for index in range(1000)
]
Reservation.objects.bulk_create(archived)
print(f"rooms={Room.objects.count()} historical_reservations={Reservation.objects.count()} users={len(students)}")

