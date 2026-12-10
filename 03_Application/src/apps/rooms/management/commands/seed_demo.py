from datetime import time, timedelta

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from apps.accounts.models import User
from apps.appointments.models import OfficeBlock
from apps.appointments.services import save_block
from apps.rooms.models import Faculty, Room


class Command(BaseCommand):
    help = "Yerel deneme için sentetik fakülte, oda, akademisyen ve ofis saati ekler."

    @transaction.atomic
    def handle(self, *args, **options):
        samples = {
            "Mühendislik Fakültesi": [("Atlas Çalışma Odası", 6), ("Poyraz Çalışma Odası", 4)],
            "Fen Fakültesi": [("Çınar Çalışma Odası", 8), ("Kuzey Çalışma Odası", 2)],
        }
        for name, rooms in samples.items():
            faculty, _ = Faculty.objects.get_or_create(name=name)
            for room_name, capacity in rooms:
                Room.objects.get_or_create(
                    faculty=faculty, name=room_name, archived=False,
                    defaults={"capacity": capacity},
                )

        academic, created = User.objects.get_or_create(
            email="ornek.akademisyen@example.test",
            defaults={
                "username": "campus-demo-academic",
                "first_name": "Örnek",
                "last_name": "Akademisyen",
                "role": User.Role.ACADEMIC,
                "faculty": Faculty.objects.get(name="Mühendislik Fakültesi"),
            },
        )
        if created:
            academic.set_unusable_password()
            academic.save(update_fields=["password"])
        if academic.role != User.Role.ACADEMIC or not academic.is_active:
            raise CommandError("Örnek akademisyen adresinde etkin bir akademisyen hesabı bulunamadı.")
        block = OfficeBlock.objects.filter(
            academic=academic, removed=False, starts_at__gt=timezone.now(),
        ).first()
        if block is None:
            tomorrow = timezone.localdate() + timedelta(days=1)
            block = save_block(academic, tomorrow, time(14), time(16))
        start = timezone.localtime(block.starts_at)
        self.stdout.write(self.style.SUCCESS(
            f"Örnek fakülteler ve odalar hazır. {academic.get_full_name()} için "
            f"{start:%d.%m.%Y %H:%M} tarihinde ofis saati açık."
        ))

