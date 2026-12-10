from datetime import timedelta

from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.db.models import Prefetch
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods, require_POST

from apps.accounts.models import User
from .models import Faculty, Reservation, ReservationSlot, Room
from .services import cancel, daily_slots, reserve, sync_completed, validate_day, slot_time


class DayForm(forms.Form):
    day = forms.DateField(
        label="Tarih", widget=forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        today = timezone.localdate()
        self.fields["day"].widget.attrs.update({
            "min": today.isoformat(), "max": (today + timedelta(days=7)).isoformat(),
        })

    def clean_day(self):
        day = self.cleaned_data["day"]
        validate_day(day)
        return day


class BookingForm(DayForm):
    hour = forms.TypedChoiceField(
        label="Başlangıç", choices=[(h, f"{h:02}:00") for h in range(8, 22)], coerce=int,
    )
    duration = forms.IntegerField(label="Süre (saat)", min_value=1, max_value=3)
    kind = forms.ChoiceField(label="Tür", choices=[("individual", "Bireysel"), ("team", "Ekip")])
    people = forms.IntegerField(label="Ekip kişi sayısı", required=False, min_value=2, max_value=12)


class RoomSearchForm(DayForm):
    q = forms.CharField(label="Oda adı", required=False, max_length=100)
    capacity = forms.IntegerField(label="En az kişi sayısı", required=False, min_value=1, max_value=12)
    hour = forms.TypedChoiceField(label="Başlangıç", choices=[(h,f"{h:02}:00") for h in range(8,22)], coerce=int)
    duration = forms.IntegerField(label="Süre (saat)", min_value=1, max_value=3)
    kind = forms.ChoiceField(label="Tür", choices=[("individual","Bireysel"),("team","Ekip")])
    available = forms.BooleanField(label="Yalnızca müsait odalar", required=False)

    def clean(self):
        data = super().clean()
        if all(k in data for k in ["day","hour","duration"]):
            if data["hour"]+data["duration"]>22 or slot_time(data["day"],data["hour"])<=timezone.now():
                self.add_error("hour","Gelecekteki, 22:00'yi aşmayan bir zaman aralığı seçin.")
        return data


def available_rooms(queryset, start, duration):
    occupied = ReservationSlot.objects.filter(starts_at__gte=start, starts_at__lt=start+timedelta(hours=duration)).values("room_id")
    return queryset.filter(is_open=True, archived=False).exclude(pk__in=occupied)


def check_student(user):
    if user.role != User.Role.STUDENT or user.is_staff:
        raise PermissionDenied


@login_required
def rooms(request):
    check_student(request.user)
    faculties = Faculty.objects.order_by("name")
    selected = request.GET.get("faculty", "")
    displayed = faculties
    if selected.isascii() and selected.isdecimal() and len(selected) <= 18:
        displayed = displayed.filter(pk=int(selected))
    search = RoomSearchForm(request.GET if "day" in request.GET else None, initial={"day":timezone.localdate()+timedelta(days=1),"hour":8,"duration":1,"kind":"individual"})
    matching = Room.objects.filter(archived=False)
    if search.is_valid():
        data=search.cleaned_data
        matching=matching.filter(name__icontains=data["q"], capacity__gte=max(data["capacity"] or 1, 2 if data["kind"]=="team" else 1))
        if data["available"]:
            matching=available_rooms(matching,slot_time(data["day"],data["hour"]),data["duration"])
    elif search.is_bound:
        matching=matching.none()
    available_ids = set(available_rooms(matching,slot_time(data["day"],data["hour"]),data["duration"]).values_list("pk",flat=True)) if search.is_valid() else None
    displayed = displayed.prefetch_related(Prefetch("room_set",queryset=matching.order_by("name")))
    now=timezone.now()
    future=Reservation.objects.filter(student=request.user,status="active",starts_at__gt=now)
    from apps.appointments.models import Appointment
    upcoming=Appointment.objects.filter(student=request.user,status__in=["pending","approved"],starts_at__gt=now).select_related("block__academic").order_by("starts_at").first()
    return render(request, "rooms.html", {
        "faculties": faculties, "displayed_faculties": displayed, "selected": selected, "search_form":search, "available_ids":available_ids, "remaining":max(0,2-future.count()), "next_room":future.select_related("room").order_by("starts_at").first(), "next_appointment":upcoming,
    })


@login_required
@require_http_methods(["GET", "POST"])
def schedule(request, room_id):
    check_student(request.user)
    room = get_object_or_404(Room.objects.select_related("faculty"), pk=room_id, archived=False)
    is_booking = request.method == "POST"
    query = request.POST if is_booking else request.GET
    today = timezone.localdate()
    selected_day = query.get("calendar-day", query.get("day"))
    day_form = DayForm({"calendar-day": selected_day} if selected_day is not None else None,
                       initial={"day": today}, prefix="calendar")
    day = day_form.cleaned_data["day"] if day_form.is_valid() else today
    slots = daily_slots(room, day) if not day_form.errors else []
    first_open = next((hour for hour, status in slots if status == "Müsait"), None)
    form = BookingForm(request.POST if is_booking else None, initial={
        "day": day, "duration": request.GET.get("duration",1) if request.GET.get("duration", "1") in ["1","2","3"] else 1, "hour": int(request.GET["hour"]) if request.GET.get("hour","") in [str(x) for x in range(8,22)] else first_open, "kind": "individual",
    })
    alternatives = None
    if form.is_valid():
        try:
            booking = reserve(request.user.pk, room.pk, **form.cleaned_data)
        except ValidationError as exc:
            data=form.cleaned_data.copy()
            form.add_error(None, exc)
            room.refresh_from_db(fields=["is_open", "archived", "capacity"])
            try:
                slots = daily_slots(room, day)
            except ValidationError:
                slots = []
            alternatives=available_rooms(Room.objects.filter(faculty=room.faculty,capacity__gte=data.get("people") or 1).exclude(pk=room.pk),slot_time(data["day"],data["hour"]),data["duration"])[:5] if data["hour"]+data["duration"]<=22 and slot_time(data["day"],data["hour"])>timezone.now() else []
        else:
            messages.success(request, f"Rezervasyon oluşturuldu. Rezervasyon numarası {booking.pk}.")
            return redirect("history")
    return render(request, "schedule.html", {
        "room": room, "slots": slots, "day_form": day_form, "form": form, "day": day, "alternatives":alternatives,
    })


@login_required
def history(request):
    check_student(request.user)
    records = Reservation.objects.filter(student=request.user)
    now = timezone.now()
    sync_completed(records, now)
    records = records.select_related("room", "room__faculty").order_by("-starts_at")
    if request.GET.get("status") in Reservation.Status.values:
        records=records.filter(status=request.GET["status"])
    if request.GET.get("period")=="upcoming":
        records=records.filter(ends_at__gt=now).order_by("starts_at")
    elif request.GET.get("period")=="past":
        records=records.filter(ends_at__lte=now)
    cutoff = now + timedelta(hours=1)
    return render(request, "history.html", {"records": records, "cutoff": cutoff, "status_choices":Reservation.Status.choices})


@login_required
@require_POST
def cancel_booking(request, pk):
    check_student(request.user)
    try:
        cancel(pk, request.user)
    except Reservation.DoesNotExist as exc:
        raise Http404 from exc
    except ValidationError as exc:
        messages.error(request, exc.messages[0])
    else:
        messages.success(request, "Rezervasyon iptal edildi.")
    return redirect("history")

