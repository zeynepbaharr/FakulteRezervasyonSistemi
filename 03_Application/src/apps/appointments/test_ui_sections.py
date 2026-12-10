from django.test import TestCase
from django.urls import reverse
from apps.accounts.models import User
from apps.rooms.models import Faculty, Room, Reservation
from apps.rooms.services import reserve
from django.utils import timezone
from datetime import timedelta


class PresentationTests(TestCase):
    def test_academic_sections_are_focused(self):
        academic = User.objects.create_user('section-academic', role='academic', first_name='Deniz', last_name='Yalçın')
        self.client.force_login(academic)
        response = self.client.get(reverse('academic_panel'))
        self.assertNotContains(response, 'id="office-hours"')
        self.assertNotContains(response, 'id="pending-appointments"')
        for section, marker in [('office', 'office-hours'), ('pending', 'pending-appointments'), ('history', 'appointment-history')]:
            response = self.client.get(reverse('academic_panel'), {'section': section})
            self.assertContains(response, f'id="{marker}"')
            self.assertContains(response, 'Deniz Yalçın')

    def test_admin_names_filters_and_filtering(self):
        manager = User.objects.create_superuser('manager', email='manager@example.test', first_name='Ece', last_name='Demir')
        student = User.objects.create_user('campus32-elif', email='elif@example.test', first_name='Elif', last_name='Aydın', email_verified=True)
        faculty = Faculty.objects.create(name='Teknoloji Fakültesi')
        room = Room.objects.create(faculty=faculty, name='Çalışma Odası A-101', capacity=4)
        reserve(student.pk, room.pk, timezone.localdate()+timedelta(days=1), 10, 1, 'individual', None)
        self.client.force_login(manager)
        for name in ['admin:accounts_user_changelist', 'admin:rooms_reservation_changelist']:
            response = self.client.get(reverse(name))
            self.assertContains(response, 'Elif Aydın')
            self.assertNotContains(response, 'campus32-elif')
            self.assertContains(response, 'Filtreler')
        response = self.client.get(reverse('admin:rooms_reservation_changelist'), {'status__exact': 'cancelled'})
        self.assertNotContains(response, 'Elif Aydın')
        self.assertContains(response, 'Filtreleri temizle')
