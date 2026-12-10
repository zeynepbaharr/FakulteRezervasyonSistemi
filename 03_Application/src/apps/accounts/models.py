from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = "student", "Öğrenci"
        ACADEMIC = "academic", "Akademisyen"
        ADMIN = "admin", "Yönetici"

    email = models.EmailField(unique=True)
    email_verified = models.BooleanField(default=True, verbose_name="E-posta doğrulandı")
    faculty = models.ForeignKey("rooms.Faculty", null=True, blank=True, on_delete=models.PROTECT)
    role = models.CharField(max_length=12, choices=Role.choices, default=Role.STUDENT)
    failed_attempts = models.PositiveSmallIntegerField(default=0)
    locked_until = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        self.email = self.email.strip().lower()
        super().save(*args, **kwargs)
