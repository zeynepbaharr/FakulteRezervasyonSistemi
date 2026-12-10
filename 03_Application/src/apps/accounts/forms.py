from uuid import uuid4

from django import forms
from django.conf import settings
from django.contrib.auth.forms import PasswordChangeForm, PasswordResetForm, SetPasswordForm
from django.db import IntegrityError, transaction

from .models import User

PASSWORD_RULE = "Şifre 8–20 karakter, en az bir harf ve bir rakam içermelidir."


def valid_password(password):
    return (
        8 <= len(password) <= 20
        and any(character.isalpha() for character in password)
        and any(character.isdigit() for character in password)
    )


class Credentials(forms.Form):
    email = forms.EmailField(label="E-posta")
    password = forms.CharField(label="Şifre", strip=False, widget=forms.PasswordInput)


class Registration(forms.Form):
    email = forms.EmailField(label="Okul e-postası")

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if email.rpartition("@")[2] != settings.STUDENT_EMAIL_DOMAIN:
            raise forms.ValidationError(f"@{settings.STUDENT_EMAIL_DOMAIN} uzantılı okul e-posta adresinizi kullanın.")
        return email


class StudentProfileForm(forms.Form):
    first_name = forms.CharField(label="Ad", max_length=50)
    last_name = forms.CharField(label="Soyad", max_length=50)
    password = forms.CharField(label="Şifre", strip=False, widget=forms.PasswordInput)
    confirm_password = forms.CharField(label="Şifre tekrar", strip=False, widget=forms.PasswordInput)

    def clean_password(self):
        password = self.cleaned_data["password"]
        if not valid_password(password):
            raise forms.ValidationError(PASSWORD_RULE)
        return password

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("password") and cleaned.get("confirm_password") != cleaned["password"]:
            self.add_error("confirm_password", "Şifreler eşleşmiyor.")
        return cleaned

    def register(self, email, *, allow_pending=False):
        details = {
            name: self.cleaned_data[name] for name in ("first_name", "last_name", "password")
        }
        try:
            with transaction.atomic():
                pending = User.objects.select_for_update().filter(email=email).first()
                if pending is None:
                    return User.objects.create_user(username=uuid4().hex, email=email, **details)
                if (
                    allow_pending and pending.role == User.Role.STUDENT
                    and pending.is_active and not pending.email_verified
                ):
                    pending.first_name = details["first_name"]
                    pending.last_name = details["last_name"]
                    pending.set_password(details["password"])
                    pending.email_verified = True
                    pending.locked_until = None
                    pending.failed_attempts = 0
                    pending.save(update_fields=[
                        "first_name", "last_name", "password", "email_verified", "locked_until", "failed_attempts",
                    ])
                    return pending
        except IntegrityError:
            pass
        self.add_error(None, "Bu bağlantıyla kayıt tamamlanamadı. Giriş yapmayı veya yeni bağlantı istemeyi deneyin.")
        return None


class DirectRegistrationForm(Registration, StudentProfileForm):
    field_order = ["first_name", "last_name", "email", "password", "confirm_password"]

    def clean_email(self):
        email = super().clean_email()
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Bu e-posta adresi zaten kayıtlı.")
        return email


class VerifiedPasswordResetForm(PasswordResetForm):
    def get_users(self, email):
        return (user for user in super().get_users(email) if user.email_verified)


class CampusPasswordRules:
    def clean(self):
        cleaned = super().clean()
        password = cleaned.get("new_password2")
        if password and not valid_password(password):
            self.add_error("new_password2", PASSWORD_RULE)
        return cleaned



class CampusSetPasswordForm(CampusPasswordRules, SetPasswordForm):
    pass


class CampusPasswordChangeForm(CampusPasswordRules, PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        current = self.fields["old_password"]
        current.label = "Mevcut şifre"
        current.widget.attrs.pop("autofocus", None)
        self.fields["new_password1"].label = "Yeni şifre"
        self.fields["new_password2"].label = "Yeni şifre tekrar"


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name"]
        labels = {"first_name": "Ad", "last_name": "Soyad"}
