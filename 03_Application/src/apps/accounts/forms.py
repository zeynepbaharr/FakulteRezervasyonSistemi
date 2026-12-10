from uuid import uuid4

from django import forms
from django.conf import settings
from django.db import IntegrityError, transaction

from .models import User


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
        password = self.cleaned_data["password"]
        if not 8 <= len(password) <= 20 or not (
            any(c.isalpha() for c in password) and any(c.isdigit() for c in password)
        ):
            raise forms.ValidationError("Şifre 8–20 karakter, en az bir harf ve bir rakam içermelidir.")
        return password

    def register(self):
        try:
            with transaction.atomic():
                return User.objects.create_user(username=uuid4().hex, **self.cleaned_data)
        except IntegrityError:
            self.add_error("email", "Bu e-posta adresi zaten kayıtlı.")
            return None

