from django.conf import settings
from django.db import models
from django.db.models import Q


class OfficeBlock(models.Model):
    academic = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    removed = models.BooleanField(default=False)

    class Meta:
        ordering = ["starts_at"]
        indexes = [models.Index(fields=["academic", "starts_at"])]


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
        )]
