from uuid import uuid4

from django import forms
from django.conf import settings
from django.contrib.auth.forms import PasswordChangeForm
from django.db import IntegrityError, transaction

from .models import User


def validate_campus_password(password):
    if not 8 <= len(password) <= 20 or not (
        any(c.isalpha() for c in password) and any(c.isdigit() for c in password)
    ):
        raise forms.ValidationError("Şifre 8–20 karakter, en az bir harf ve bir rakam içermelidir.")
    return password


class Credentials(forms.Form):
    email = forms.EmailField(label="E-posta")
    password = forms.CharField(label="Şifre", strip=False, max_length=4096, widget=forms.PasswordInput(attrs={"autocomplete": "current-password"}))


class Registration(Credentials):
    first_name = forms.CharField(label="Ad", max_length=50)
    last_name = forms.CharField(label="Soyad", max_length=50)
    field_order = ["first_name", "last_name", "email", "password"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["email"].widget.attrs["autocomplete"] = "email"
        self.fields["password"].widget.attrs.update({"autocomplete": "new-password", "minlength": 8, "maxlength": 20})
        self.fields["password"].help_text = "8–20 karakter, en az bir harf ve bir rakam kullanın."

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if email.rpartition("@")[2] != settings.STUDENT_EMAIL_DOMAIN:
            raise forms.ValidationError(f"@{settings.STUDENT_EMAIL_DOMAIN} uzantılı okul e-posta adresinizi kullanın.")
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Bu e-posta adresi zaten kayıtlı.")
        return email

    def clean_password(self):
        return validate_campus_password(self.cleaned_data["password"])

    def register(self):
        try:
            with transaction.atomic():
                return User.objects.create_user(username=uuid4().hex, **self.cleaned_data)
        except IntegrityError:
            self.add_error("email", "Bu e-posta adresi zaten kayıtlı.")
            return None


class CampusPasswordChangeForm(PasswordChangeForm):
    """Zeynep 987ea96: authenticated password change, without reset/email flows."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["old_password"].label = "Mevcut şifre"
        self.fields["old_password"].widget.attrs.pop("autofocus", None)
        self.fields["new_password1"].label = "Yeni şifre"
        self.fields["new_password2"].label = "Yeni şifre tekrar"
        for name in ("new_password1", "new_password2"):
            self.fields[name].widget.attrs.update({"minlength": 8, "maxlength": 20})

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("new_password2"):
            try:
                validate_campus_password(cleaned["new_password2"])
            except forms.ValidationError as exc:
                self.add_error("new_password2", exc)
        return cleaned


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name"]
        labels = {"first_name": "Ad", "last_name": "Soyad"}

