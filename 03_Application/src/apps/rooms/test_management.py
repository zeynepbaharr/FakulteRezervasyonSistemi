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
        self.student = User.objects.create_user(username="student-test", email="student@example.test")
        self.faculty = Faculty.objects.create(name="Deneme Fakültesi")
        self.room = Room.objects.create(name="Deneme Odası", capacity=6, faculty=self.faculty)
        self.client.force_login(self.admin)

    def room_action(self, action):
        return self.client.post(reverse("admin:rooms_room_changelist"), {
            "action": action, "_selected_action": self.room.pk,
        })

    def booking(self):
        return reserve(self.student.pk, self.room.pk, timezone.localdate() + timedelta(days=1), 10, 1, "individual", None)

    def test_room_close_cancels_booking_and_reopening_does_not_restore_it(self):
        item = self.booking()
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
