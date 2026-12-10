from datetime import timedelta

from django.contrib.auth.hashers import make_password
from django.db import IntegrityError, connection
from django.db.migrations.executor import MigrationExecutor
from django.test import TransactionTestCase
from django.utils import timezone


class AccountHistoryMigrationTests(TransactionTestCase):
    """Only Django's disposable test DB is migrated; no application DB is touched."""
    def setUp(self):
        self.final_targets = MigrationExecutor(connection).loader.graph.leaf_nodes()

    def restore(self):
        MigrationExecutor(connection).migrate(self.final_targets)

    def migrate_fixture(self, targets, legacy_flag=None):
        # Explicitly remove both sibling histories in the disposable DB before constructing
        # one historical branch; targeting a sibling alone does not unapply the other.
        base = [("accounts", "0002_user_faculty"),
                ("rooms", "0002_remove_room_unique_faculty_room_name_room_archived_and_more"),
                ("appointments", "0001_initial")]
        MigrationExecutor(connection).migrate(base)
        executor = MigrationExecutor(connection)
        executor.migrate(targets)
        old = executor.loader.project_state(targets).apps
        try:
            Faculty = old.get_model("rooms", "Faculty")
            Room = old.get_model("rooms", "Room")
            User = old.get_model("accounts", "User")
            Reservation = old.get_model("rooms", "Reservation")
            Slot = old.get_model("rooms", "ReservationSlot")
            Block = old.get_model("appointments", "OfficeBlock")
            Appointment = old.get_model("appointments", "Appointment")
            faculty = Faculty.objects.create(name="Sentetik Geçiş Fakültesi")
            values = {"email_verified": legacy_flag} if legacy_flag is not None else {}
            password = make_password("MigrationPass42")
            student = User.objects.create(username="migrate-student", email="migrate-student@example.test", password=password,
                role="student", failed_attempts=4, locked_until=timezone.now()+timedelta(minutes=15), **values)
            academic = User.objects.create(username="migrate-academic", email="migrate-academic@example.test", role="academic", faculty=faculty, **values)
            room = Room.objects.create(faculty=faculty, name="Korunan oda", capacity=6)
            start = timezone.now()+timedelta(days=1)
            reservation = Reservation.objects.create(student=student, room=room, starts_at=start, ends_at=start+timedelta(hours=1), people=2)
            slot = Slot.objects.create(reservation=reservation, room=room, starts_at=start)
            block = Block.objects.create(academic=academic, starts_at=start, ends_at=start+timedelta(hours=1))
            appointment = Appointment.objects.create(block=block, student=student, starts_at=start, topic="Korunan görüşme konusu", status="approved")
            ids = [obj.pk for obj in [student, academic, room, reservation, slot, block, appointment]]
            self.restore()
            from apps.accounts.models import User as CurrentUser
            from apps.rooms.models import Reservation as CurrentReservation, ReservationSlot, Room as CurrentRoom
            from apps.appointments.models import Appointment as CurrentAppointment, OfficeBlock
            updated = CurrentUser.objects.get(pk=student.pk)
            self.assertEqual(updated.password, password)
            self.assertTrue(updated.check_password("MigrationPass42"))
            self.assertEqual(updated.failed_attempts, 4)
            self.assertEqual(updated.locked_until, student.locked_until)
            self.assertEqual(updated.email_verified, True if legacy_flag is None else legacy_flag)
            self.assertEqual(CurrentUser.objects.count(), 2)
            actual = [updated.pk, CurrentUser.objects.get(pk=academic.pk).pk, CurrentRoom.objects.get().pk,
                      CurrentReservation.objects.get().pk, ReservationSlot.objects.get().pk, OfficeBlock.objects.get().pk,
                      CurrentAppointment.objects.get().pk]
            self.assertEqual(ids, actual)
            self.assertEqual(CurrentReservation.objects.get().people, 2)
            self.assertEqual(CurrentAppointment.objects.get().topic, "Korunan görüşme konusu")
            self.assertEqual(CurrentAppointment.objects.get().status, "approved")
        finally:
            self.restore()

    def test_upgrade_common_v11_database_without_data_loss(self):
        self.migrate_fixture([("accounts", "0002_user_faculty"), ("rooms", "0002_remove_room_unique_faculty_room_name_room_archived_and_more"), ("appointments", "0001_initial")])

    def test_upgrade_dilara_database_without_data_loss(self):
        self.migrate_fixture([("accounts", "0004_alter_user_email_alter_user_faculty_alter_user_role"),
            ("rooms", "0003_alter_faculty_options_alter_reservation_options_and_more"), ("appointments", "0002_appointment_appointment_topic_length_and_more")])

    def test_upgrade_zeynep_database_preserves_unused_email_metadata(self):
        self.migrate_fixture([("accounts", "0003_user_email_verified"),
            ("rooms", "0002_remove_room_unique_faculty_room_name_room_archived_and_more"), ("appointments", "0001_initial")], legacy_flag=False)

    def test_case_duplicate_email_blocks_upgrade_without_deleting_users(self):
        targets = [("accounts", "0002_user_faculty"), ("rooms", "0002_remove_room_unique_faculty_room_name_room_archived_and_more"), ("appointments", "0001_initial")]
        executor = MigrationExecutor(connection)
        executor.migrate(targets)
        User = executor.loader.project_state(targets).apps.get_model("accounts", "User")
        User.objects.create(username="case-one", email="Case@example.test", password="!")
        duplicate = User.objects.create(username="case-two", email="case@example.test", password="!")
        try:
            with self.assertRaises(IntegrityError):
                self.restore()
            self.assertEqual(User.objects.count(), 2)
        finally:
            # Remove only this disposable invalid fixture so the test DB can return to its final schema.
            User.objects.filter(pk=duplicate.pk).delete()
            self.restore()
