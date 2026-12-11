from django.conf import settings
from django.db import models
from django.db.models import Q
from django.db.models.functions import Length, Trim
from django.db.models.lookups import GreaterThanOrEqual, LessThanOrEqual


class OfficeBlock(models.Model):
    academic = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    removed = models.BooleanField(default=False)

    class Meta:
        ordering = ["starts_at"]
        indexes = [models.Index(fields=["academic", "starts_at"])]
        constraints = [models.CheckConstraint(condition=Q(ends_at__gt=models.F("starts_at")), name="office_positive_duration")]


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Talep edildi"
        APPROVED = "approved", "Onaylandı"
        REJECTED = "rejected", "Reddedildi"
        CANCELLED = "cancelled", "İptal edildi"
        EXPIRED = "expired", "Süresi doldu"
        COMPLETED = "completed", "Tamamlandı"

    block = models.ForeignKey(OfficeBlock, on_delete=models.PROTECT, related_name="appointments")
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    starts_at = models.DateTimeField()
    topic = models.CharField(max_length=200)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.PENDING)

    class Meta:
        ordering = ["starts_at"]
        constraints = [models.UniqueConstraint(
            fields=["block", "starts_at"],
            condition=Q(status__in=["pending", "approved"]),
            name="unique_active_appointment_slot",
        ), models.CheckConstraint(
            condition=GreaterThanOrEqual(Length(Trim("topic")), 10) & LessThanOrEqual(Length("topic"), 200),
            name="appointment_topic_length",
        ), models.CheckConstraint(
            condition=Q(status__in=["pending", "approved", "rejected", "cancelled", "expired", "completed"]),
            name="appointment_valid_status",
        )]
