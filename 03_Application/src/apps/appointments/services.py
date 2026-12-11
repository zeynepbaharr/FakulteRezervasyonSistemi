from datetime import datetime, time, timedelta

from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.utils import timezone

from apps.accounts.models import User
from apps.accounts.permissions import lock_role
from .models import Appointment, OfficeBlock

STEP = timedelta(minutes=20)
LIVE = (Appointment.Status.PENDING, Appointment.Status.APPROVED)


def sync_status(queryset, now):
    queryset.filter(status=Appointment.Status.PENDING, starts_at__lte=now).update(
        status=Appointment.Status.EXPIRED,
    )
    queryset.filter(status=Appointment.Status.APPROVED, starts_at__lte=now - STEP).update(
        status=Appointment.Status.COMPLETED,
    )


def slots(block):
    count = (block.ends_at - block.starts_at) // STEP
    return [block.starts_at + index * STEP for index in range(count)]


@transaction.atomic
def save_block(academic, day, start, end, pk=None):
    lock_role(academic.pk, User.Role.ACADEMIC)
    starts_at = timezone.make_aware(datetime.combine(day, start))
    ends_at = timezone.make_aware(datetime.combine(day, end))
    duration = ends_at - starts_at
    now = timezone.now()
    if not time(8) <= start < end <= time(18) or not STEP <= duration <= timedelta(hours=4) or duration % STEP:
        raise ValidationError("08.00–18.00 arasında, en fazla 4 saatlik ve 20 dakikanın katı bir süre seçin.")
    if starts_at <= now:
        raise ValidationError("Gelecekteki bir başlangıç saati seçin.")
    active = OfficeBlock.objects.filter(academic=academic, removed=False)
    block = active.get(pk=pk) if pk else OfficeBlock(academic=academic)
    if pk and block.starts_at <= now:
        raise ValidationError("Başlamış bir ofis saati düzenlenemez.")
    if active.exclude(pk=pk).filter(starts_at__lt=ends_at, ends_at__gt=starts_at).exists():
        raise ValidationError("Bu saatler mevcut bir blokla çakışıyor.")
    block.starts_at, block.ends_at = starts_at, ends_at
    if pk and block.appointments.filter(status__in=LIVE).exclude(starts_at__in=slots(block)).exists():
        raise ValidationError("Değişiklik mevcut bir randevunun dilimini kaldırıyor.")
    block.save()
    return block


@transaction.atomic
def remove_block(academic, pk):
    lock_role(academic.pk, User.Role.ACADEMIC)
    block = OfficeBlock.objects.get(academic=academic, pk=pk, removed=False)
    now = timezone.now()
    if block.starts_at <= now:
        raise ValidationError("Başlamış bir ofis saati silinemez.")
    block.appointments.filter(status__in=LIVE).update(status=Appointment.Status.CANCELLED)
    block.removed = True
    block.save(update_fields=["removed"])


@transaction.atomic
def request_appointment(student, block_id, start, topic):
    student = lock_role(student.pk, User.Role.STUDENT)
    topic = topic.strip()
    if not 10 <= len(topic) <= 200:
        raise ValidationError({"topic": "Görüşme konusu 10–200 karakter olmalıdır."})
    academic_id = OfficeBlock.objects.values_list("academic_id", flat=True).get(pk=block_id)
    lock_role(academic_id, User.Role.ACADEMIC)
    block = OfficeBlock.objects.get(pk=block_id, removed=False)
    now = timezone.now()
    if start <= now or start not in slots(block):
        raise ValidationError("Geçerli bir gelecek dilimi seçin.")
    active = Appointment.objects.filter(block__academic_id=academic_id)
    sync_status(active, now)
    if active.filter(student=student, starts_at__date=timezone.localtime(start).date(), status__in=LIVE).exists():
        raise ValidationError("Bu akademisyenden aynı gün için aktif bir randevunuz var.")
    if block.appointments.filter(starts_at=start, status__in=LIVE).exists():
        raise ValidationError("Bu dilim dolu.")
    try:
        with transaction.atomic():
            return Appointment.objects.create(block=block, student=student, starts_at=start, topic=topic)
    except IntegrityError as exc:
        raise ValidationError("Bu dilim dolu. Başka bir saat seçin.") from exc


@transaction.atomic
def decide(academic, pk, decision):
    lock_role(academic.pk, User.Role.ACADEMIC)
    if decision not in {"approve", "reject"}:
        raise ValidationError("Geçerli bir karar seçin.")
    item = Appointment.objects.select_for_update().get(block__academic=academic, pk=pk)
    if item.status != Appointment.Status.PENDING or item.starts_at <= timezone.now():
        raise ValidationError("Yalnızca gelecekteki bekleyen talepler değerlendirilebilir.")
    item.status = {"approve": Appointment.Status.APPROVED, "reject": Appointment.Status.REJECTED}[decision]
    item.save(update_fields=["status"])


@transaction.atomic
def cancel(student, pk):
    lock_role(student.pk, User.Role.STUDENT)
    academic_id = Appointment.objects.values_list("block__academic_id", flat=True).get(student=student, pk=pk)
    # Same lock order as booking and block edits: student, academic, appointment.
    User.objects.select_for_update().get(pk=academic_id)
    item = Appointment.objects.select_for_update().get(student=student, pk=pk)
    if item.status not in LIVE or item.starts_at - timezone.now() < timedelta(hours=1):
        raise ValidationError("Randevuyu en az 60 dakika önceden iptal edebilirsiniz.")
    item.status = Appointment.Status.CANCELLED
    item.save(update_fields=["status"])
