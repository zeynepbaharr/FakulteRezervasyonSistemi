from datetime import timedelta
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from django.db import connection
from django.test.utils import CaptureQueriesContext
from apps.accounts.models import User
from .models import Faculty, Room
from .services import reserve, slot_time
from .views import available_rooms


class DiscoveryTests(TestCase):
    def setUp(self):
        self.student=User.objects.create_user('discovery',email='discovery@example.test',email_verified=True)
        self.faculty=Faculty.objects.create(name='Sentetik keşif fakültesi')
        self.room=Room.objects.create(name='Sentetik A',faculty=self.faculty,capacity=6)
        self.other=Room.objects.create(name='Sentetik B',faculty=self.faculty,capacity=4)
        self.day=timezone.localdate()+timedelta(days=1)
        self.client.force_login(self.student)

    def test_search_excludes_overlap_but_keeps_adjacent_time(self):
        reserve(self.student.pk,self.room.pk,self.day,10,2,'individual',None)
        params={'day':self.day.isoformat(),'hour':11,'duration':1,'kind':'team','capacity':4,'available':'on'}
        response=self.client.get(reverse('rooms'),params)
        rooms=[room.pk for faculty in response.context['displayed_faculties'] for room in faculty.room_set.all()]
        self.assertEqual(rooms,[self.other.pk])
        self.assertIn(self.room,available_rooms(Room.objects.all(),slot_time(self.day,12),1))

    def test_invalid_search_cannot_offer_past_or_four_hour_booking(self):
        for duration in [0,4]:
            response=self.client.get(reverse('rooms'),{'day':self.day.isoformat(),'hour':10,'duration':duration,'kind':'individual'})
            self.assertTrue(response.context['search_form'].errors)
            self.assertEqual(response.context['displayed_faculties'][0].room_set.count(),0)

    def test_conflict_suggests_same_faculty_capacity_safely(self):
        reserve(self.student.pk,self.room.pk,self.day,10,1,'individual',None)
        response=self.client.post(reverse('schedule',args=[self.room.pk]),{'day':self.day.isoformat(),'hour':10,'duration':1,'kind':'team','people':4})
        self.assertEqual([r.pk for r in response.context['alternatives']],[self.other.pk])
        # Simulate a close that commits after the view read its initial calendar.
        from unittest.mock import patch
        from django.core.exceptions import ValidationError
        def close_during_reserve(*args, **kwargs):
            Room.objects.filter(pk=self.room.pk).update(is_open=False)
            raise ValidationError("Oda kapalı.")
        with patch('apps.rooms.views.reserve',side_effect=close_during_reserve):
            response=self.client.post(reverse('schedule',args=[self.room.pk]),{'day':self.day.isoformat(),'hour':11,'duration':1,'kind':'individual'})
        self.assertFalse(response.context['room'].is_open)
        self.assertTrue(all(status=='Kapalı' for hour,status in response.context['slots']))
        self.assertNotContains(response,'Rezervasyonu oluştur')

    def test_dashboard_uses_future_quota_and_private_records(self):
        reserve(self.student.pk,self.room.pk,self.day,10,1,'individual',None)
        response=self.client.get(reverse('rooms'))
        self.assertEqual(response.context['remaining'],1)
        self.assertEqual(response.context['next_room'].student_id,self.student.pk)

    def test_search_query_count_does_not_grow_per_room(self):
        Room.objects.bulk_create([Room(name=f'Sentetik {i}',faculty=self.faculty,capacity=6) for i in range(30)])
        with CaptureQueriesContext(connection) as captured:
            response=self.client.get(reverse('rooms'))
            self.assertEqual(response.status_code,200)
        self.assertLessEqual(len(captured),12)

    def test_academic_search_and_nearest_available_are_real(self):
        from datetime import time
        from apps.appointments.services import save_block
        academic=User.objects.create_user('discovery-academic',email='discovery-academic@example.test',role=User.Role.ACADEMIC,faculty=self.faculty,first_name='Sentetik Hoca')
        save_block(academic,self.day,time(10),time(11))
        response=self.client.get(reverse('academics'),{'q':'Sentetik','available':'1','faculty':self.faculty.pk})
        self.assertEqual([p.pk for p in response.context['people']],[academic.pk])
        self.assertEqual(response.context['people'][0].next_available,slot_time(self.day,10))
