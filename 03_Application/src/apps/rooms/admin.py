from django.contrib import admin, messages
from django.core.exceptions import ValidationError
from django.shortcuts import redirect
from django.utils import timezone

from .models import Faculty, Reservation, Room
from .services import archive_room, set_room_open, sync_completed


admin.site.register(Faculty)


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ["name", "faculty", "capacity", "is_open", "archived"]
    list_filter = ["faculty", "is_open", "archived"]
    readonly_fields = ["is_open", "archived"]
    actions = ["close_rooms", "reopen_rooms", "archive_rooms"]
    list_per_page = 25

    def has_delete_permission(self, request, obj=None):
        return False

    @admin.action(description="Seçili odaları kapat ve gelecekteki rezervasyonları iptal et")
    def close_rooms(self, request, queryset):
        for pk in queryset.filter(archived=False).values_list("pk", flat=True):
            set_room_open(pk, False)

    @admin.action(description="Seçili odaları yeniden aç")
    def reopen_rooms(self, request, queryset):
        for pk in queryset.filter(archived=False).values_list("pk", flat=True):
            set_room_open(pk, True)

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
class ReservationAdmin(admin.ModelAdmin):
    list_display = ["id", "room", "student", "starts_at", "ends_at", "status"]
    list_filter = ["room__faculty", "starts_at", "status"]
    list_select_related = ["room", "student"]
    readonly_fields = ["room", "student", "starts_at", "ends_at", "people", "status"]
    date_hierarchy = "starts_at"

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
    return redirect("login")


admin.site.login = admin_login
admin.site.site_header = "Kampüs Rezervasyon Yönetimi"
