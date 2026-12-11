from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.functions import Lower

from .managers import UserManager


class User(AbstractUser):
    objects = UserManager()

    def __str__(self):
        return self.get_full_name() or self.email or "Kullanıcı"

    class Role(models.TextChoices):
        STUDENT = "student", "Öğrenci"
        ACADEMIC = "academic", "Akademisyen"
        ADMIN = "admin", "Yönetici"

    email = models.EmailField("E-posta", unique=True)
    # CR-03: historical flags reset by 0007; only token consumption supplies new proof.
    email_verified = models.BooleanField(default=False, verbose_name="E-posta doğrulandı", editable=False)
    verification_digest = models.CharField(max_length=64, blank=True, editable=False)
    verification_sent_at = models.DateTimeField(null=True, editable=False)
    verified_at = models.DateTimeField(null=True, editable=False)
    faculty = models.ForeignKey("rooms.Faculty", verbose_name="Fakülte", null=True, blank=True, on_delete=models.PROTECT)
    role = models.CharField("Rol", max_length=12, choices=Role.choices, default=Role.STUDENT)
    failed_attempts = models.PositiveSmallIntegerField(default=0)
    locked_until = models.DateTimeField(null=True, blank=True)

    class Meta(AbstractUser.Meta):
        verbose_name = "hesap"
        verbose_name_plural = "Hesaplar"
        constraints = [models.UniqueConstraint(Lower("email"), name="unique_email_case_insensitive")]

    @property
    def can_manage(self):
        return self.is_active and self.is_staff and (self.is_superuser or self.role == self.Role.ADMIN)

    def _get_session_auth_hash(self, secret=None):
        base_hash = super()._get_session_auth_hash(secret=secret)
        if self.role != self.Role.STUDENT:
            return base_hash
        from django.utils.crypto import salted_hmac
        return salted_hmac("campus.student-verification-session", base_hash + str(self.email_verified), secret=secret, algorithm="sha256").hexdigest()

    def save(self, *args, **kwargs):
        self.email = self.email.strip().lower()
        if self.pk and self.role == self.Role.STUDENT and (kwargs.get("update_fields") is None or "email" in kwargs["update_fields"]):
            previous = type(self).objects.filter(pk=self.pk).values_list("email",flat=True).first()
            if previous and previous != self.email:
                self.email_verified, self.verified_at, self.verification_digest = False, None, ""
                if kwargs.get("update_fields") is not None:
                    kwargs["update_fields"]=set(kwargs["update_fields"]) | {"email_verified","verified_at","verification_digest"}
        super().save(*args, **kwargs)


class VerificationLimit(models.Model):
    key = models.CharField(max_length=64, unique=True)
    window_start = models.DateTimeField()
    count = models.PositiveIntegerField(default=0)
