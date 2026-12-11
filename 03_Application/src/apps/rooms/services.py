from datetime import datetime, time, timedelta

from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.utils import timezone

from apps.accounts.models import User
from apps.accounts.permissions import lock_role
from .models import Reservation, ReservationSlot, Room


def sync_completed(queryset, now):
    return queryset.filter(status=Reservation.Status.ACTIVE, ends_at__lte=now).update(
        status=Reservation.Status.COMPLETED,
    )


def slot_time(day, hour):
    return timezone.make_aware(datetime.combine(day, time(hour)))


def validate_day(day):
    today = timezone.localdate()
    if not today <= day <= today + timedelta(days=7):
        raise ValidationError("Bugün ile yedi gün sonrası arasında bir tarih seçin.")


@transaction.atomic
def reserve(student_id, room_id, day, hour, duration, kind, people):
    student = lock_role(student_id, User.Role.STUDENT)
    room = Room.objects.select_for_update().get(pk=room_id)
    now = timezone.now()
    validate_day(day)
    if type(hour) is not int or type(duration) is not int or not 8 <= hour < 22 or not 1 <= duration <= 3 or hour + duration > 22:
        raise ValidationError({"duration": "08.00–22.00 içinde ardışık 1–3 saat seçin."})
    starts_at = slot_time(day, hour)
    if starts_at <= now:
        raise ValidationError({"hour": "Başlamış zaman dilimini seçemezsiniz."})
    if not room.is_open or room.archived:
        raise ValidationError("Oda kapalı.")
    if kind == "individual":
        people = 1
    elif kind != "team" or type(people) is not int or not 2 <= people <= room.capacity:
        raise ValidationError({"people": "Ekip kişi sayısı 2 ile oda kapasitesi arasında olmalıdır."})
    active_count = Reservation.objects.filter(
        student=student, status=Reservation.Status.ACTIVE, starts_at__gt=now,
    ).count()
    if active_count >= 2:
        raise ValidationError("En fazla iki aktif rezervasyonunuz olabilir.")
    try:
        with transaction.atomic():
            reservation = Reservation.objects.create(
                student=student, room=room, starts_at=starts_at,
                ends_at=starts_at + timedelta(hours=duration), people=people,
            )
            ReservationSlot.objects.bulk_create([
                ReservationSlot(reservation=reservation, room=room, starts_at=starts_at + timedelta(hours=offset))
                for offset in range(duration)
            ])
    except IntegrityError as exc:
        raise ValidationError({"hour": "Seçtiğiniz saatlerden en az biri dolu."}) from exc
    return reservation


@transaction.atomic
def cancel(reservation_id, student):
    lock_role(student.pk, User.Role.STUDENT)
    room_id = Reservation.objects.values_list("room_id", flat=True).get(pk=reservation_id, student=student)
    Room.objects.select_for_update().get(pk=room_id)
    reservation = Reservation.objects.select_for_update().get(pk=reservation_id, student=student)
    if reservation.status != Reservation.Status.ACTIVE or (
        reservation.starts_at - timezone.now() < timedelta(hours=1)
    ):
        raise ValidationError("Aktif rezervasyonlar en az 60 dakika önceden iptal edilebilir.")
    reservation.status = Reservation.Status.CANCELLED
    reservation.save(update_fields=["status"])
    reservation.slots.all().delete()


def daily_slots(room, day):
    validate_day(day)
    taken = set(room.reservationslot_set.filter(
        starts_at__gte=slot_time(day, 8), starts_at__lt=slot_time(day, 22),
    ).values_list("starts_at", flat=True))
    now = timezone.now()
    slots = []
    for hour in range(8, 22):
        starts_at = slot_time(day, hour)
        status = "Müsait"
        if not room.is_open or room.archived:
            status = "Kapalı"
        elif starts_at in taken:
            status = "Dolu"
        elif starts_at <= now:
            status = "Geçmiş"
        slots.append((hour, status))
    return slots


@transaction.atomic
def set_room_open(room_id, is_open):
    room = Room.objects.select_for_update().get(pk=room_id)
    if room.archived:
        return
    room.is_open = is_open
    room.save(update_fields=["is_open"])
    if not is_open:
        reservations = Reservation.objects.filter(
            room=room, status=Reservation.Status.ACTIVE, starts_at__gt=timezone.now(),
        )
        ids = list(reservations.values_list("pk", flat=True))
        ReservationSlot.objects.filter(reservation_id__in=ids).delete()
        reservations.update(status=Reservation.Status.ADMIN_CANCELLED)


@transaction.atomic
def archive_room(room_id):
    room = Room.objects.select_for_update().get(pk=room_id)
    history = Reservation.objects.filter(room=room)
    if history.filter(status=Reservation.Status.ACTIVE, ends_at__gt=timezone.now()).exists():
        raise ValidationError(f"{room.name} odası aktif rezervasyonları olduğu için kaldırılamaz.")
    if not history.exists():
        room.delete()
        return
    room.archived = True
    room.is_open = False
    room.save(update_fields=["archived", "is_open"])
