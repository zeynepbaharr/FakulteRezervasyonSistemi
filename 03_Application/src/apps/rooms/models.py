from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Q


class Faculty(models.Model):
    name = models.CharField("Fakülte adı", max_length=120, unique=True)

    class Meta:
        verbose_name = "fakülte"
        verbose_name_plural = "Fakülteler"

    def __str__(self):
        return self.name


class Room(models.Model):
    faculty = models.ForeignKey(Faculty, verbose_name="Fakülte", on_delete=models.PROTECT)
    name = models.CharField("Oda adı", max_length=120)
    capacity = models.PositiveSmallIntegerField("Kapasite", validators=[MinValueValidator(1), MaxValueValidator(12)])
    is_open = models.BooleanField("Açık", default=True)
    archived = models.BooleanField("Arşivlendi", default=False)

    class Meta:
        verbose_name = "oda"
        verbose_name_plural = "Odalar"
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

    student = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="Öğrenci", on_delete=models.PROTECT)
    room = models.ForeignKey(Room, verbose_name="Oda", on_delete=models.PROTECT)
    starts_at = models.DateTimeField("Başlangıç")
    ends_at = models.DateTimeField("Bitiş")
    people = models.PositiveSmallIntegerField("Kişi sayısı")
    status = models.CharField("Durum", max_length=16, choices=Status.choices, default=Status.ACTIVE)

    class Meta:
        verbose_name = "rezervasyon"
        verbose_name_plural = "Rezervasyonlar"
        indexes = [models.Index(fields=["room", "starts_at"]), models.Index(fields=["student", "status"])]
        constraints = [
            models.CheckConstraint(condition=Q(ends_at__gt=models.F("starts_at")), name="reservation_positive_duration"),
            models.CheckConstraint(condition=Q(people__range=(1, 12)), name="reservation_people_range"),
            models.CheckConstraint(condition=Q(status__in=["active", "cancelled", "admin_cancelled", "completed"]), name="reservation_valid_status"),
        ]


class ReservationSlot(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name="slots")
    room = models.ForeignKey(Room, on_delete=models.PROTECT)
    starts_at = models.DateTimeField()

    class Meta:
        constraints = [models.UniqueConstraint(fields=["room", "starts_at"], name="unique_occupied_room_slot")]
