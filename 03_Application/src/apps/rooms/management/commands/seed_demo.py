"""Fictional presentation data, kept separate from automated fixtures and real databases."""
import os
from datetime import time, timedelta
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone
from apps.accounts.models import User
from apps.appointments.models import OfficeBlock, Appointment
from apps.appointments.services import save_block, request_appointment, decide
from apps.rooms.models import Faculty, Room, Reservation
from apps.rooms.services import reserve


class Command(BaseCommand):
    help = "Yalnızca campus-demo- adlı yerel SQLite dosyasında kurgusal sunum verileri oluşturur; mevcut kayıtları değiştirmez."

    @transaction.atomic
    def handle(self, *args, **options):
        db = settings.DATABASES['default']
        password = os.getenv('CAMPUS_DEMO_PASSWORD', '')
        if not settings.DEBUG or db['ENGINE'] != 'django.db.backends.sqlite3' or not Path(str(db['NAME'])).name.startswith('campus-demo-'):
            raise CommandError('Ayrı bir campus-demo-*.sqlite3 dosyası ve DEBUG=1 gerekir.')
        if len(password) < 12:
            raise CommandError('CAMPUS_DEMO_PASSWORD ortam değişkenine en az 12 karakterlik yerel demo şifresi verin.')
        if User.objects.exclude(username__startswith='campus32-').exists():
            raise CommandError('Bu veritabanında sunum komutuna ait olmayan hesaplar var; hiçbir kayıt değiştirilmedi.')
        faculties = [Faculty.objects.get_or_create(name=n)[0] for n in ['Teknoloji Fakültesi', 'Orman Fakültesi', 'Ziraat Fakültesi']]
        rooms = []
        for i, (name, capacity) in enumerate([('Çalışma Odası A-101', 4), ('Grup Çalışma Odası A-102', 8), ('Sessiz Çalışma Odası B-201', 2), ('Çalışma Odası B-202', 6), ('Grup Çalışma Odası B-204', 10), ('Çalışma Odası C-301', 4)]):
            rooms.append(Room.objects.get_or_create(faculty=faculties[i//2], name=name, defaults={'capacity': capacity, 'is_open': i != 5})[0])
        def account(key, name, role, faculty=None):
            first, last = name.split(' ', 1)
            user, created = User.objects.get_or_create(username='campus32-'+key, defaults={'email': key+'@'+(settings.STUDENT_EMAIL_DOMAIN if role == 'student' else 'example.test'), 'first_name': first, 'last_name': last, 'role': role, 'faculty': faculty, 'email_verified': True, 'is_staff': role == 'admin', 'is_superuser': role == 'admin'})
            if created:
                user.set_password(password)
                user.save(update_fields=['password'])
            return user
        students = [account(key, name, 'student') for key, name in [('elif', 'Elif Aydın'), ('mert', 'Mert Kaya'), ('zeynep', 'Zeynep Arslan'), ('eren', 'Eren Yıldız')]]
        academics = [account(key, name, 'academic', faculties[i%3]) for i, (key, name) in enumerate([('deniz', 'Deniz Yalçın'), ('selin', 'Selin Arslan'), ('burak', 'Burak Koç'), ('ayse', 'Ayşe Demir')])]
        account('ece', 'Ece Demir', 'admin')
        tomorrow = timezone.localdate()+timedelta(days=1)
        for i, student in enumerate(students):
            if not Reservation.objects.filter(student=student).exists():
                reserve(student.pk, rooms[i].pk, tomorrow, 10+i, 1, 'individual', None)
        for i, academic in enumerate(academics):
            block = OfficeBlock.objects.filter(academic=academic, removed=False).first()
            if block is None:
                block = save_block(academic, tomorrow, time(14), time(16))
            if not Appointment.objects.filter(block__academic=academic).exists() and block.starts_at > timezone.now():
                item = request_appointment(students[i], block.pk, block.starts_at, ['Bitirme projesi çalışma planı', 'Ders seçimi hakkında görüşme', 'Staj başvurusu hazırlığı', 'Proje sunumu değerlendirmesi'][i])
                if i in [1, 2]:
                    decide(academic, item.pk, 'approve' if i == 1 else 'reject')
        self.stdout.write(self.style.SUCCESS('Sunum kayıtları hazır. Mevcut hesaplar ve şifreler değiştirilmedi.'))
