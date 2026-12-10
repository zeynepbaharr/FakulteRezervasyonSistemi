from functools import wraps
from hashlib import sha256

from django.conf import settings
from django.contrib import messages
from django.core import signing
from django.core.cache import cache
from django.core.mail import send_mail
from django.http import Http404
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods

from .forms import DirectRegistrationForm, Registration, StudentProfileForm
from .models import User

signup_signer = signing.TimestampSigner(salt="campus.student-signup-v2", sep="~")


def email_feature(view):
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if not settings.EMAIL_ACCOUNT_FLOWS:
            raise Http404
        return view(request, *args, **kwargs)

    return wrapped


def can_register(email):
    return not User.objects.filter(email=email).exclude(
        role=User.Role.STUDENT, is_active=True, email_verified=False,
    ).exists()


def send_verification(request, email):
    token = signup_signer.sign_object(email)
    url = request.build_absolute_uri(reverse("verify_email", args=[token]))
    send_mail(
        "Kampüs Rezervasyon e-posta doğrulaması",
        f"Okul e-postanızı doğrulayıp hesabınızı oluşturmak için bağlantıyı açın:\n{url}\n\n"
        "Bağlantı 24 saat geçerlidir. Kaydı siz başlatmadıysanız e-postayı yok sayabilirsiniz.",
        settings.DEFAULT_FROM_EMAIL,
        [email],
    )


@require_http_methods(["GET", "POST"])
def register(request):
    if not settings.EMAIL_ACCOUNT_FLOWS:
        form = DirectRegistrationForm(request.POST if request.method == "POST" else None)
        if form.is_valid() and form.register(form.cleaned_data["email"]):
            messages.success(request, "Öğrenci hesabınız oluşturuldu. Şimdi giriş yapabilirsiniz.")
            return redirect("login")
        return render(request, "auth.html", {
            "form": form, "title": "Öğrenci kaydı", "registration": True,
        })

    form = Registration(request.POST if request.method == "POST" else None)
    if form.is_valid():
        email = form.cleaned_data["email"]
        key = "student-signup:" + sha256(email.encode()).hexdigest()
        if can_register(email) and cache.add(key, True, timeout=60):
            try:
                send_verification(request, email)
            except OSError:
                cache.delete(key)
                form.add_error(None, "Doğrulama e-postası gönderilemedi. Lütfen tekrar deneyin.")
        if not form.errors:
            return redirect("verification_sent")
    return render(request, "auth.html", {
        "form": form, "title": "Doğrulama e-postası gönder", "registration": True, "email_flows": True,
    })


@require_http_methods(["GET", "POST"])
@email_feature
def verify_email(request, token):
    try:
        email = signup_signer.unsign_object(token, max_age=86400)
    except signing.BadSignature:
        email = ""
    if not email or email.rpartition("@")[2] != settings.STUDENT_EMAIL_DOMAIN or not can_register(email):
        return render(request, "accounts/verification_invalid.html", status=400)
    form = StudentProfileForm(request.POST if request.method == "POST" else None)
    if form.is_valid() and form.register(email, allow_pending=True):
        messages.success(request, "Öğrenci hesabınız oluşturuldu. Şimdi giriş yapabilirsiniz.")
        return redirect("login")
    return render(request, "accounts/account_form.html", {
        "title": "Öğrenci kaydını tamamla",
        "form": form,
        "description": f"{email} adresi doğrulandı. Adınızı ve şifrenizi belirleyin.",
    })

