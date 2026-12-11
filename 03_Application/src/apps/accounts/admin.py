from django.contrib import admin
from django import forms
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import AdminUserCreationForm, UserChangeForm
from django.db.models import Q

from .models import User
from apps.rooms.admin_lists import ListControlsMixin


class AcademicCreationForm(AdminUserCreationForm):
    class Meta(AdminUserCreationForm.Meta):
        model = User
        fields = ["username", "email", "first_name", "last_name", "faculty"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name in ("email", "first_name", "last_name", "faculty"):
            self.fields[name].required = True

    def clean_email(self):
        return self.cleaned_data["email"].lower()

    def clean(self):
        cleaned = super().clean()
        if self.data.get("account_role", User.Role.ACADEMIC) != User.Role.ACADEMIC:
            raise forms.ValidationError("Bu panel yalnızca akademisyen hesabı oluşturur.")
        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.ACADEMIC
        if commit:
            user.save()
        return user


class AccountChangeForm(UserChangeForm):
    def clean(self):
        cleaned = super().clean()
        if self.instance.role == User.Role.ACADEMIC and not cleaned.get("faculty"):
            self.add_error("faculty", "Akademisyen hesabı için fakülte seçin.")
        return cleaned


@admin.register(User)
class AccountAdmin(ListControlsMixin, UserAdmin):
    search_fields = ('first_name', 'last_name', 'email')
    search_hint = 'Ad soyad veya e-posta'
    control_filters = (('role__exact', 'Rol', User.Role.choices), ('faculty__id__exact', 'Fakülte', 'faculties'), ('is_active__exact', 'Hesap durumu', [('1', 'Etkin'), ('0', 'Pasif')]), ('email_verified__exact', 'E-posta doğrulaması', [('1', 'Doğrulandı'), ('0', 'Bekliyor')]))
    list_per_page = 25
    add_form = AcademicCreationForm
    form = AccountChangeForm
    add_fieldsets = ((None, {"fields": (
        "username", "email", "first_name", "last_name", "faculty", "password1", "password2",
    )}),)
    fieldsets = ((None, {"fields": ("email", "first_name", "last_name", "faculty", "role", "is_active", "email_verified", "verification_date")}),)
    readonly_fields = ("role", "email_verified", "verification_date")
    list_display = ("display_name", "email", "role", "faculty", "is_active")
    list_filter = ("role", "faculty", "is_active", "email_verified")
    actions = ["activate", "deactivate"]

    @admin.display(description="Ad soyad", ordering="first_name")
    def display_name(self, obj):
        return obj.get_full_name() or "Ad soyad girilmemiş"

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        if request.user.is_superuser:
            return queryset
        return queryset.exclude(Q(role=User.Role.ADMIN) | Q(is_staff=True) | Q(is_superuser=True))

    def has_delete_permission(self, request, obj=None):
        return False

    @admin.action(description="Seçili hesapları aktifleştir")
    def activate(self, request, queryset):
        queryset.update(is_active=True)

    @admin.action(description="Seçili hesapları pasifleştir")
    def deactivate(self, request, queryset):
        queryset.exclude(pk=request.user.pk).update(is_active=False)

    @admin.display(description="E-posta doğrulama tarihi")
    def verification_date(self, obj):
        return obj.verified_at or "Kaydedilmedi"
