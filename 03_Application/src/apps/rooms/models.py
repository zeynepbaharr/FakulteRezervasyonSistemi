from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Q


class Faculty(models.Model):
    name = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.name


class Room(models.Model):
    faculty = models.ForeignKey(Faculty, on_delete=models.PROTECT)
    name = models.CharField(max_length=120)
    capacity = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(12)])
    is_open = models.BooleanField(default=True)
    archived = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["faculty", "name"], condition=Q(archived=False), name="unique_faculty_room_name"),
            models.CheckConstraint(condition=Q(capacity__range=(1, 12)), name="valid_room_capacity"),
        ]

    def __str__(self):
        return self.name


class Reservation(models.Model):
    class Status(models.TextChoices):
        ACTIVE = "active", "Aktif"
        CANCELLED = "cancelled", "İptal edildi"
        ADMIN_CANCELLED = "admin_cancelled", "Yönetici tarafından iptal"
        COMPLETED = "completed", "Tamamlandı"

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    room = models.ForeignKey(Room, on_delete=models.PROTECT)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    people = models.PositiveSmallIntegerField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)

    class Meta:
        indexes = [models.Index(fields=["room", "starts_at"]), models.Index(fields=["student", "status"])]


class ReservationSlot(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name="slots")
    room = models.ForeignKey(Room, on_delete=models.PROTECT)
    starts_at = models.DateTimeField()

    class Meta:
        constraints = [models.UniqueConstraint(fields=["room", "starts_at"], name="unique_occupied_room_slot")]
