from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from .models import Faculty, Reservation, Room
from .services import reserve


class ManagementTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(username="admin-test", email="admin@example.test")
        self.student = User.objects.create_user(username="student-test", email="student@example.test", email_verified=True)
        self.faculty = Faculty.objects.create(name="Deneme Fakültesi")
        self.room = Room.objects.create(name="Deneme Odası", capacity=6, faculty=self.faculty)
        self.client.force_login(self.admin)

    def room_action(self, action):
        data = {
            "action": action, "_selected_action": self.room.pk,
        }
        response = self.client.post(reverse("admin:rooms_room_changelist"), data)
        if action == "close_rooms":
            self.assertEqual(response.status_code, 200)
            response = self.client.post(reverse("admin:rooms_room_changelist"), data | {"confirm_close": "yes"})
        return response

    def test_room_closure_requires_confirmation_with_reservation_count(self):
        self.booking()
        response = self.client.post(reverse("admin:rooms_room_changelist"), {
            "action": "close_rooms", "_selected_action": self.room.pk,
        })
        self.assertContains(response, "1 aktif rezervasyon")
        self.room.refresh_from_db()
        self.assertTrue(self.room.is_open)
        self.assertEqual(Reservation.objects.get().status, Reservation.Status.ACTIVE)

    def booking(self):
        return reserve(self.student.pk, self.room.pk, timezone.localdate() + timedelta(days=1), 10, 1, "individual", None)

    def test_room_close_cancels_booking_and_reopening_does_not_restore_it(self):
        item = self.booking()
        preview = self.client.post(reverse("admin:rooms_room_changelist"), {
            "action": "close_rooms", "_selected_action": self.room.pk,
        })
        self.assertContains(preview, "1 aktif rezervasyon")
        self.room.refresh_from_db()
        item.refresh_from_db()
        self.assertTrue(self.room.is_open)
        self.assertEqual(item.status, Reservation.Status.ACTIVE)
        self.assertEqual(self.room_action("close_rooms").status_code, 302)
        self.room.refresh_from_db()
        item.refresh_from_db()
        self.assertFalse(self.room.is_open)
        self.assertEqual(item.status, Reservation.Status.ADMIN_CANCELLED)
        self.assertFalse(item.slots.exists())
        self.assertEqual(self.room_action("reopen_rooms").status_code, 302)
        self.room.refresh_from_db()
        item.refresh_from_db()
        self.assertTrue(self.room.is_open)
        self.assertEqual(item.status, Reservation.Status.ADMIN_CANCELLED)

    def test_room_removal_preserves_history_and_blocks_active_bookings(self):
        item = self.booking()
        self.room_action("archive_rooms")
        self.room.refresh_from_db()
        self.assertFalse(self.room.archived)
        self.room_action("close_rooms")
        self.room_action("archive_rooms")
        self.room.refresh_from_db()
        self.assertTrue(self.room.archived)
        item.refresh_from_db()
        self.assertEqual(item.room_id, self.room.pk)

    def test_admin_creates_academic_with_faculty(self):
        response = self.client.post(reverse("admin:accounts_user_add"), {
            "username": "ornek-akademisyen", "email": "hoca@example.test", "first_name": "Örnek",
            "last_name": "Hoca", "faculty": self.faculty.pk, "password1": "ExamplePass42!",
            "password2": "ExamplePass42!", "_save": "Kaydet",
        })
        self.assertEqual(response.status_code, 302, getattr(response, "context_data", None))
        academic = User.objects.get(email="hoca@example.test")
        self.assertEqual(academic.role, User.Role.ACADEMIC)
        self.assertTrue(academic.check_password("ExamplePass42!"))
        self.assertEqual(academic.faculty, self.faculty)
        self.assertFalse(academic.is_staff)

    def test_deactivation_blocks_existing_student_session(self):
        self.client.force_login(self.student)
        self.assertEqual(self.client.get(reverse("rooms")).status_code, 200)
        User.objects.filter(pk=self.student.pk).update(is_active=False)
        self.assertRedirects(self.client.get(reverse("rooms")), "/giris/?next=/")

    def test_reservation_list_filters_by_faculty_and_date(self):
        wanted = self.booking()
        other_faculty = Faculty.objects.create(name="Diğer Fakülte")
        other_room = Room.objects.create(name="Diğer Oda", capacity=4, faculty=other_faculty)
        day = timezone.localtime(wanted.starts_at).date()
        reserve(self.student.pk, other_room.pk, day, 10, 1, "individual", None)
        previous = wanted.starts_at - timedelta(days=1)
        Reservation.objects.create(
            room=self.room, student=self.student, starts_at=previous,
            ends_at=previous + timedelta(hours=1), people=1, status=Reservation.Status.COMPLETED,
        )
        response = self.client.get(reverse("admin:rooms_reservation_changelist"), {
            "room__faculty__id__exact": self.faculty.pk,
            "starts_at__year": day.year,
            "starts_at__month": day.month,
            "starts_at__day": day.day,
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context["cl"].result_list), [wanted])

    def test_faculty_create_edit_delete_and_protected_delete(self):
        self.assertEqual(self.client.post(reverse("admin:rooms_faculty_add"), {"name": "Yeni Fakülte"}).status_code, 302)
        faculty = Faculty.objects.get(name="Yeni Fakülte")
        self.assertEqual(self.client.post(reverse("admin:rooms_faculty_change", args=[faculty.pk]), {"name": "Düzenlenmiş Fakülte"}).status_code, 302)
        self.assertEqual(self.client.post(reverse("admin:rooms_faculty_delete", args=[faculty.pk]), {"post": "yes"}).status_code, 302)
        self.assertFalse(Faculty.objects.filter(pk=faculty.pk).exists())
        response = self.client.post(reverse("admin:rooms_faculty_delete", args=[self.faculty.pk]), {"post": "yes"})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Faculty.objects.filter(pk=self.faculty.pk).exists())

    def test_room_update_and_duplicate_name_validation(self):
        url = reverse("admin:rooms_room_change", args=[self.room.pk])
        self.assertEqual(self.client.post(url, {"name": "Yeni Oda Adı", "faculty": self.faculty.pk, "capacity": 12}).status_code, 302)
        self.room.refresh_from_db()
        self.assertEqual((self.room.name, self.room.capacity), ("Yeni Oda Adı", 12))
        response = self.client.post(reverse("admin:rooms_room_add"), {"name": self.room.name, "faculty": self.faculty.pk, "capacity": 2})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Room.objects.filter(name=self.room.name, faculty=self.faculty).count(), 1)

    def test_reactivation_and_academic_existing_session(self):
        academic = User.objects.create_user("passive-academic", email="passive-academic@example.test", role=User.Role.ACADEMIC, email_verified=True)
        self.client.force_login(academic)
        self.assertEqual(self.client.get(reverse("academic_panel")).status_code, 200)
        User.objects.filter(pk=academic.pk).update(is_active=False)
        self.assertEqual(self.client.get(reverse("academic_panel")).status_code, 302)
        self.client.force_login(self.admin)
        self.client.post(reverse("admin:accounts_user_changelist"), {"action": "activate", "_selected_action": academic.pk})
        academic.refresh_from_db()
        self.assertTrue(academic.is_active)
        self.client.force_login(academic)
        self.assertEqual(self.client.get(reverse("academic_panel")).status_code, 200)
