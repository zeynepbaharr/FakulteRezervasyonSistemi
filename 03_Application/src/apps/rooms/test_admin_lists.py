from datetime import timedelta
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from apps.accounts.models import User
from .models import Faculty, Room, Reservation
from .services import reserve


class AdminListTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser('manager', email='manager@example.test')
        self.student = User.objects.create_user('elif', email='elif@example.test', first_name='Elif', last_name='Aydın', email_verified=True)
        self.faculty = Faculty.objects.create(name='Teknoloji Fakültesi')
        self.room = Room.objects.create(faculty=self.faculty, name='Çalışma Odası A-101', capacity=4)
        self.day = timezone.localdate()+timedelta(days=1)
        self.item = reserve(self.student.pk, self.room.pk, self.day, 10, 1, 'individual', None)
        self.url = reverse('admin:rooms_reservation_changelist')
        self.client.force_login(self.admin)

    def test_combined_filters_search_and_retained_values(self):
        query = {'q':'Elif Aydın', 'room__faculty__id__exact':str(self.faculty.pk), 'starts_at__date__gte':str(self.day), 'starts_at__date__lte':str(self.day), 'status__exact':'active'}
        response = self.client.get(self.url, query)
        self.assertEqual(list(response.context['cl'].queryset), [self.item])
        self.assertEqual(response.context['list_controls']['q'].value(), 'Elif Aydın')
        self.assertContains(response, 'value="active" selected')
        self.assertContains(response, '1 rezervasyon')
        self.assertContains(response, 'Detay')
        self.assertNotContains(response, 'id="changelist-filter"')
        self.assertNotContains(response, 'Kayıt sayılarını göster')
        query['q'] = 'A-101'
        self.assertEqual(self.client.get(self.url, query).context['cl'].result_count, 1)
        query['status__exact'] = 'cancelled'
        self.assertEqual(self.client.get(self.url, query).context['cl'].result_count, 0)
        self.assertEqual(self.client.get(self.url).context['cl'].result_count, 1)

    def test_date_bounds_invalid_values_and_empty_controls(self):
        for query, count in [({'starts_at__date__gte':str(self.day+timedelta(days=1))}, 0), ({'starts_at__date__lte':str(self.day-timedelta(days=1))}, 0), ({'status__exact':'','q':''},1)]:
            response=self.client.get(self.url,query)
            self.assertEqual(response.context['cl'].result_count,count)
        for query in [{'starts_at__date__gte':'invalid'}, {'status__exact':'invalid'}]:
            response=self.client.get(self.url,query)
            self.assertEqual(response.status_code,200)
            self.assertTrue(response.context['list_controls'].errors)

    def test_pagination_preserves_search_and_filters(self):
        Reservation.objects.bulk_create([Reservation(student=self.student, room=self.room, starts_at=self.item.starts_at+timedelta(days=i+1), ends_at=self.item.ends_at+timedelta(days=i+1), people=1) for i in range(30)])
        response=self.client.get(self.url,{'q':'Elif','status__exact':'active','p':'2'})
        self.assertEqual(response.context['cl'].result_count,31)
        self.assertEqual(len(response.context['cl'].result_list),6)
        self.assertContains(response,'q=Elif')
        self.assertContains(response,'status__exact=active')

    def test_shared_lists_and_authorization(self):
        for name,query in [('admin:accounts_user_changelist',{'q':'Elif','role__exact':'student'}),('admin:rooms_room_changelist',{'q':'A-101','is_open__exact':'1'}),('admin:rooms_faculty_changelist',{'q':'Teknoloji'})]:
            response=self.client.get(reverse(name),query)
            self.assertEqual(response.status_code,200)
            self.assertEqual(response.context['cl'].result_count,1)
            self.assertContains(response,'Filtrele')
        self.client.force_login(self.student)
        self.assertEqual(self.client.get(self.url).status_code,403)
