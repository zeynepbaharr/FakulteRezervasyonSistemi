from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.functions import Lower

from .managers import UserManager


class User(AbstractUser):
    objects = UserManager()
    class Role(models.TextChoices):
        STUDENT = "student", "Öğrenci"
        ACADEMIC = "academic", "Akademisyen"
        ADMIN = "admin", "Yönetici"

    email = models.EmailField("E-posta", unique=True)
    # Historical compatibility with 987ea96 databases only; no verification gate or mail flow.
    email_verified = models.BooleanField(default=True, verbose_name="E-posta doğrulandı", editable=False)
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

    def save(self, *args, **kwargs):
        self.email = self.email.strip().lower()
        super().save(*args, **kwargs)
