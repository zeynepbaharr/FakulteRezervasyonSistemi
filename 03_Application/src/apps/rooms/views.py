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
from .models import Faculty, Reservation, Room
from .services import cancel, daily_slots, reserve, sync_completed, validate_day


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
    displayed = displayed.prefetch_related(Prefetch(
        "room_set", queryset=Room.objects.filter(archived=False).order_by("name"),
    ))
    return render(request, "rooms.html", {
        "faculties": faculties, "displayed_faculties": displayed, "selected": selected,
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
        "day": day, "duration": 1, "hour": first_open, "kind": "individual",
    })
    if form.is_valid():
        try:
            booking = reserve(request.user.pk, room.pk, **form.cleaned_data)
        except ValidationError as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, f"Rezervasyon oluşturuldu. Rezervasyon numarası {booking.pk}.")
            return redirect("history")
    return render(request, "schedule.html", {
        "room": room, "slots": slots, "day_form": day_form, "form": form, "day": day,
    })


@login_required
def history(request):
    check_student(request.user)
    records = Reservation.objects.filter(student=request.user)
    now = timezone.now()
    sync_completed(records, now)
    records = records.select_related("room", "room__faculty").order_by("-starts_at")
    cutoff = now + timedelta(hours=1)
    return render(request, "history.html", {"records": records, "cutoff": cutoff})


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

