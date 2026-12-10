from datetime import timedelta

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.accounts.models import User
from apps.rooms.models import Faculty
from apps.rooms.views import check_student
from . import services
from .forms import AppointmentForm, OfficeBlockForm
from .models import Appointment, OfficeBlock


def check_academic(user):
    if user.role != User.Role.ACADEMIC or user.is_staff:
        raise PermissionDenied


@login_required
def academics(request):
    check_student(request.user)
    people = User.objects.filter(role=User.Role.ACADEMIC, is_active=True).select_related("faculty")
    people=people.filter(Q(first_name__icontains=request.GET.get("q", "")[:100]) | Q(last_name__icontains=request.GET.get("q", "")[:100]))
    faculty = request.GET.get("faculty", "")
    if faculty.isdecimal() and len(faculty) <= 18:
        people = people.filter(faculty_id=int(faculty))
    now=timezone.now()
    people=list(people.order_by("last_name","first_name"))
    identifiers=[person.pk for person in people]
    blocks=OfficeBlock.objects.filter(academic_id__in=identifiers,removed=False,ends_at__gt=now)
    busy=set(Appointment.objects.filter(block__in=blocks,status__in=services.LIVE).values_list("block_id","starts_at"))
    nearest={}
    for block in blocks:
        for start in services.slots(block):
            if start>now and (block.pk,start) not in busy:
                nearest[block.academic_id]=min(nearest.get(block.academic_id,start),start)
    for person in people:
        person.next_available=nearest.get(person.pk)
    if request.GET.get("available")=="1":
        people=[person for person in people if person.next_available]
    return render(request, "academics.html", {
        "people": people,
        "faculties": Faculty.objects.order_by("name"), "selected": faculty,
    })


@login_required
def availability(request, pk):
    check_student(request.user)
    academic = get_object_or_404(User, pk=pk, role=User.Role.ACADEMIC, is_active=True)
    now = timezone.now()
    blocks = OfficeBlock.objects.filter(academic=academic, removed=False, ends_at__gt=now)
    busy = set(Appointment.objects.filter(block__in=blocks, starts_at__gt=now, status__in=services.LIVE)
               .values_list("block_id", "starts_at"))
    days = {}
    for block in blocks:
        for start in services.slots(block):
            if start > now:
                day = timezone.localtime(start).date()
                days.setdefault(day, []).append((block.pk, start, int(start.timestamp()), (block.pk, start) in busy))
    return render(request, "availability.html", {"academic": academic, "days": days})


@login_required
def book(request, block_id, stamp):
    check_student(request.user)
    block = get_object_or_404(OfficeBlock, pk=block_id, removed=False, academic__is_active=True)
    starts = next((slot for slot in services.slots(block) if int(slot.timestamp()) == stamp), None)
    if starts is None:
        raise Http404
    if starts <= timezone.now():
        messages.error(request, "Bu randevu dilimi artık geçmişte kaldı.")
        return redirect("availability", pk=block.academic_id)
    form = AppointmentForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        try:
            services.request_appointment(request.user, block_id, starts, form.cleaned_data["topic"])
        except (OfficeBlock.DoesNotExist, User.DoesNotExist) as exc:
            raise Http404 from exc
        except ValidationError as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, "Randevu talebiniz gönderildi.")
            return redirect("appointment_history")
    return render(request, "appointment_form.html", {"form": form, "academic": block.academic, "starts": starts})


@login_required
def history(request):
    check_student(request.user)
    records = Appointment.objects.filter(student=request.user)
    now = timezone.now()
    services.sync_status(records, now)
    if request.GET.get("status") in Appointment.Status.values:
        records=records.filter(status=request.GET["status"])
    if request.GET.get("period")=="upcoming":
        records=records.filter(starts_at__gt=now)
    elif request.GET.get("period")=="past":
        records=records.filter(starts_at__lte=now)
    return render(request, "appointment_history.html", {
        "records": records.select_related("block__academic").order_by("-starts_at"),
        "cutoff": now + timedelta(hours=1), "status_choices":Appointment.Status.choices,
    })


@login_required
@require_POST
def cancel(request, pk):
    check_student(request.user)
    try:
        services.cancel(request.user, pk)
    except Appointment.DoesNotExist as exc:
        raise Http404 from exc
    except ValidationError as exc:
        messages.error(request, exc.messages[0])
    else:
        messages.success(request, "Randevu iptal edildi.")
    return redirect("appointment_history")


@login_required
def panel(request):
    check_academic(request.user)
    records = Appointment.objects.filter(block__academic=request.user)
    now = timezone.now()
    services.sync_status(records, now)
    return render(request, "academic_panel.html", {
        "records": records.select_related("student"),
        "today_records":records.filter(status="approved",starts_at__date=timezone.localdate()).select_related("student").order_by("starts_at"),
        "upcoming_records":records.filter(status="approved",starts_at__gt=now).select_related("student").order_by("starts_at")[:10],
        "pending": records.filter(status=Appointment.Status.PENDING).select_related("student"),
        "history": records.exclude(status=Appointment.Status.PENDING).select_related("student").order_by("-starts_at"),
        "blocks": OfficeBlock.objects.filter(academic=request.user, removed=False),
        "now": now,
    })


@login_required
def block_form(request, pk=None):
    check_academic(request.user)
    block = get_object_or_404(OfficeBlock, pk=pk, academic=request.user, removed=False) if pk else None
    initial = {}
    if block:
        start = timezone.localtime(block.starts_at)
        initial = {"day": start.date(), "start": start.time(), "end": timezone.localtime(block.ends_at).time()}
    form = OfficeBlockForm(request.POST if request.method == "POST" else None, initial=initial)
    if form.is_valid():
        try:
            services.save_block(request.user, **form.cleaned_data, pk=pk)
        except OfficeBlock.DoesNotExist as exc:
            raise Http404 from exc
        except ValidationError as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, "Ofis saati kaydedildi.")
            return redirect("academic_panel")
    return render(request, "block_form.html", {"form": form, "office_block": block})


@login_required
@require_POST
def remove_block(request, pk):
    check_academic(request.user)
    try:
        services.remove_block(request.user, pk)
    except OfficeBlock.DoesNotExist as exc:
        raise Http404 from exc
    except ValidationError as exc:
        messages.error(request, exc.messages[0])
    else:
        messages.success(request, "Ofis saati kaldırıldı. Bekleyen ve onaylı randevular iptal edildi.")
    return redirect("academic_panel")


@login_required
@require_POST
def decide(request, pk, decision):
    check_academic(request.user)
    if decision not in {"approve", "reject"}:
        raise Http404
    try:
        services.decide(request.user, pk, decision)
    except Appointment.DoesNotExist as exc:
        raise Http404 from exc
    except ValidationError as exc:
        messages.error(request, exc.messages[0])
    else:
        messages.success(request, "Randevu durumu güncellendi.")
    return redirect("academic_panel")
