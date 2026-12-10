from django import forms
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import AdminUserCreationForm
from django.core.exceptions import PermissionDenied

from .models import User


class CampusAccountCreationForm(AdminUserCreationForm):
    account_role = forms.ChoiceField(
        label="Hesap türü",
        choices=[(User.Role.ACADEMIC, "Akademisyen"), (User.Role.ADMIN, "Yönetici (tam yetki)")],
        initial=User.Role.ACADEMIC,
        required=False,
    )
    class Meta(AdminUserCreationForm.Meta):
        model = User
        fields = ["username", "email", "first_name", "last_name", "faculty"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name in ("email", "first_name", "last_name"):
            self.fields[name].required = True

    def clean_email(self):
        return self.cleaned_data["email"].lower()

    def clean(self):
        cleaned = super().clean()
        role = cleaned.get("account_role") or User.Role.ACADEMIC
        if role == User.Role.ACADEMIC and not cleaned.get("faculty"):
            self.add_error("faculty", "Akademisyen hesabı için fakülte seçin.")
        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = self.cleaned_data.get("account_role") or User.Role.ACADEMIC
        user.is_staff = user.is_superuser = user.role == User.Role.ADMIN
        if commit:
            user.save()
        return user


@admin.register(User)
class AccountAdmin(UserAdmin):
    add_form = CampusAccountCreationForm
    add_fieldsets = ((None, {"fields": (
        "username", "email", "first_name", "last_name", "faculty", "account_role", "password1", "password2",
    )}),)
    fieldsets = ((None, {"fields": ("email", "first_name", "last_name", "faculty", "role", "is_active")}),)
    readonly_fields = ("role",)
    list_display = ("email", "first_name", "last_name", "role", "faculty", "is_active")
    list_filter = ("role", "faculty", "is_active")
    actions = ["activate", "deactivate"]

    def save_model(self, request, obj, form, change):
        if not change and obj.role == User.Role.ADMIN and not request.user.is_superuser:
            raise PermissionDenied
        super().save_model(request, obj, form, change)

    def has_delete_permission(self, request, obj=None):
        return False

    @admin.action(description="Seçili hesapları aktifleştir")
    def activate(self, request, queryset):
        queryset.update(is_active=True)

    @admin.action(description="Seçili hesapları pasifleştir")
    def deactivate(self, request, queryset):
        queryset.exclude(pk=request.user.pk).update(is_active=False)
