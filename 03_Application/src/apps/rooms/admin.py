from django import forms
from django.contrib import admin, messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.contrib.admin.helpers import ACTION_CHECKBOX_NAME
from django.db.models import Count, Q
from django.db import transaction
from django.shortcuts import redirect
from django.template.response import TemplateResponse
from django.utils import timezone

from .models import Faculty, Reservation, Room
from .admin_lists import ListControlsMixin
from django.urls import reverse
from django.utils.html import format_html
from .services import archive_room, set_room_open, sync_completed


@admin.register(Faculty)
class FacultyAdmin(ListControlsMixin, admin.ModelAdmin):
    search_fields = ('name',)
    search_hint = 'Fakülte adı'
    list_per_page = 25


class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ["faculty", "name", "capacity"]

    def clean(self):
        data = super().clean()
        if data.get("faculty") and data.get("name") and not self.instance.archived:
            duplicates = Room.objects.filter(faculty=data["faculty"], name=data["name"], archived=False).exclude(pk=self.instance.pk)
            if duplicates.exists():
                self.add_error("name", "Bu fakültede aynı adlı bir oda zaten var.")
        return data


@admin.register(Room)
class RoomAdmin(ListControlsMixin, admin.ModelAdmin):
    search_fields = ('name',)
    search_hint = 'Oda adı'
    control_filters = (('faculty__id__exact', 'Fakülte', 'faculties'), ('is_open__exact', 'Oda durumu', [('1', 'Açık'), ('0', 'Kapalı')]), ('archived__exact', 'Arşiv', [('1', 'Arşivlendi'), ('0', 'Güncel')]))
    form = RoomForm
    list_display = ["name", "faculty", "capacity", "is_open", "archived"]
    list_filter = ["faculty", "is_open", "archived"]
    readonly_fields = ["is_open", "archived"]
    actions = ["close_rooms", "reopen_rooms", "archive_rooms"]
    list_per_page = 25

    @transaction.atomic
    def changeform_view(self, request, object_id=None, form_url="", extra_context=None):
        if request.method == "POST":
            faculty_id = request.POST.get("faculty", "")
            if faculty_id.isascii() and faculty_id.isdecimal() and len(faculty_id) <= 18:
                # Serializes same-faculty additions before validating the conditional name constraint.
                Faculty.objects.select_for_update().filter(pk=int(faculty_id)).first()
        return super().changeform_view(request, object_id, form_url, extra_context)

    def has_delete_permission(self, request, obj=None):
        return False

    @admin.action(description="Seçili odaları kapat ve gelecekteki rezervasyonları iptal et")
    def close_rooms(self, request, queryset):
        if request.POST.get("confirm_close") != "yes":
            rooms = queryset.filter(archived=False, is_open=True).select_related("faculty").annotate(future_count=Count(
                "reservation", filter=Q(reservation__status=Reservation.Status.ACTIVE, reservation__starts_at__gt=timezone.now()),
            ))
            if not rooms:
                self.message_user(request, "Kapatılabilecek açık oda seçilmedi.", level=messages.WARNING)
                return None
            return TemplateResponse(request, "admin/rooms/confirm_close.html", {
                **self.admin_site.each_context(request), "title": "Odaları kapatmayı onaylayın",
                "rooms": rooms, "opts": self.model._meta, "action_checkbox_name": ACTION_CHECKBOX_NAME,
                "total": sum(room.future_count for room in rooms),
            })
        for pk in queryset.filter(archived=False).values_list("pk", flat=True):
            set_room_open(pk, False)
        self.message_user(request, "Seçili odalar kapatıldı. Gelecekteki aktif rezervasyonlar iptal edildi.")

    @admin.action(description="Seçili odaları yeniden aç")
    def reopen_rooms(self, request, queryset):
        for pk in queryset.filter(archived=False).values_list("pk", flat=True):
            set_room_open(pk, True)
        self.message_user(request, "Seçili odalar yeniden açıldı. Önceden iptal edilen rezervasyonlar değişmedi.")

    @admin.action(description="Seçili odaları kaldır")
    def archive_rooms(self, request, queryset):
        for pk in queryset.filter(archived=False).values_list("pk", flat=True):
            try:
                archive_room(pk)
            except ValidationError as exc:
                self.message_user(request, exc.messages[0], level=messages.ERROR)
            else:
                self.message_user(request, "Oda listeden kaldırıldı.")


@admin.register(Reservation)
class ReservationAdmin(ListControlsMixin, admin.ModelAdmin):
    search_fields = ('student__first_name', 'student__last_name', 'room__name')
    search_hint = 'Öğrenci adı soyadı veya oda adı'
    control_filters = (('room__faculty__id__exact', 'Fakülte', 'faculties'), ('starts_at__date__gte', 'Başlangıç tarihi', 'date'), ('starts_at__date__lte', 'Bitiş tarihi', 'date'), ('status__exact', 'Durum', Reservation.Status.choices))
    list_display = ["room", "student_name", "starts_at", "ends_at", "status_badge", "detail_link"]
    list_display_links = None
    list_filter = ["room__faculty", "starts_at", "status"]
    list_select_related = ["room", "student"]
    readonly_fields = ["room", "student_name", "starts_at", "ends_at", "people", "status"]
    @admin.display(description="Öğrenci", ordering="student__first_name")
    def student_name(self, obj):
        return obj.student.get_full_name() or "Ad soyad girilmemiş"

    @admin.display(description="Durum", ordering="status")
    def status_badge(self, obj):
        style = {'active': 'available', 'completed': 'state-completed', 'cancelled': 'state-closed', 'admin_cancelled': 'state-closed'}[obj.status]
        return format_html('<span class="state {}">{}</span>', style, obj.get_status_display())

    @admin.display(description="İşlem")
    def detail_link(self, obj):
        return format_html('<a href="{}">Detay</a>', reverse('admin:rooms_reservation_change', args=[obj.pk]))

    def changelist_view(self, request, extra_context=None):
        if self.has_view_or_change_permission(request):
            sync_completed(Reservation.objects.all(), timezone.now())
        return super().changelist_view(request, extra_context)
    list_per_page = 25

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


def admin_login(request, extra_context=None):
    if request.user.is_authenticated:
        if not request.user.can_manage:
            raise PermissionDenied
        return redirect("admin:index")
    return redirect("login")


admin.site.login = admin_login
admin.site.has_permission = lambda request: request.user.is_authenticated and request.user.can_manage
admin.site.site_header = "Kampüs Rezervasyon Yönetimi"
admin.site.site_title = "Kampüs Yönetimi"
admin.site.index_title = "Fakülte, oda ve hesap yönetimi"
admin.site.site_url = None
admin.site.index_template = "faculty_admin_index.html"

# Index-only aggregates; application ownership and Django permission checks remain in place.
_original_index = admin.site.index

def management_index(request, extra_context=None):
    from django.db.models import Count
    from apps.accounts.models import User
    context = dict(extra_context or {})
    if request.user.can_manage and request.user.has_perm('accounts.view_user') and request.user.has_perm('rooms.view_room'):
        context['dashboard'] = {
            'faculty': Faculty.objects.count(),
            'rooms': Room.objects.filter(archived=False).aggregate(total=Count('id'), opened=Count('id',filter=Q(is_open=True)), closed=Count('id',filter=Q(is_open=False))),
            'users': User.objects.aggregate(students=Count('id',filter=Q(role='student')), academics=Count('id',filter=Q(role='academic')), active=Count('id',filter=Q(is_active=True)), inactive=Count('id',filter=Q(is_active=False)), verified=Count('id',filter=Q(role='student',email_verified=True)), waiting=Count('id',filter=Q(role='student',email_verified=False))),
            'today': Reservation.objects.filter(starts_at__date=timezone.localdate()).count(),
        }
    return _original_index(request, context)

admin.site.index = management_index
