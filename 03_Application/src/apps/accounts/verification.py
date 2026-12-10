"""Single use, email bound verification. Tokens travel in URL fragments, never access logs."""
import hashlib
import math
import secrets
from smtplib import SMTPException
from datetime import timedelta
from urllib.parse import urlsplit

from django import forms
from django.conf import settings
from django.core import signing
from django.core.mail import EmailMultiAlternatives
from django.db import transaction
from django.shortcuts import render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.utils.crypto import constant_time_compare, salted_hmac
from django.views.decorators.http import require_http_methods
from django.views.decorators.cache import never_cache

from .models import User, VerificationLimit

SALT = "campus-email-verification-v1"


def trusted_origin():
    origin = settings.PUBLIC_APP_URL.rstrip("/")
    parsed = urlsplit(origin)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc or parsed.username or parsed.password or parsed.query or parsed.fragment or parsed.path:
        raise ValueError("Invalid configured application origin")
    if not settings.DEBUG and (parsed.scheme != "https" or not settings.EMAIL_HOST or settings.EMAIL_BACKEND != "django.core.mail.backends.smtp.EmailBackend"):
        raise ValueError("Production requires HTTPS and SMTP")
    return origin


@transaction.atomic
def send_verification(user_id, remote_addr):
    now = timezone.now()
    key = salted_hmac(SALT, remote_addr or "unknown").hexdigest()
    VerificationLimit.objects.get_or_create(key=key, defaults={"window_start": now})
    limit = VerificationLimit.objects.select_for_update().get(key=key)
    if now - limit.window_start >= timedelta(hours=1):
        limit.window_start, limit.count = now, 0
    if limit.count >= settings.VERIFICATION_IP_LIMIT:
        return False
    # Count all attempts including unknown accounts and delivery failures.
    limit.count += 1
    limit.save()
    user = User.objects.select_for_update().filter(pk=user_id, role=User.Role.STUDENT, is_active=True, email_verified=False).first()
    if not user or (user.verification_sent_at and (now-user.verification_sent_at).total_seconds() < settings.VERIFICATION_COOLDOWN):
        return False
    account_key = salted_hmac(SALT, "account:" + user.email).hexdigest()
    VerificationLimit.objects.get_or_create(key=account_key, defaults={"window_start": now})
    account_limit = VerificationLimit.objects.select_for_update().get(key=account_key)
    if now-account_limit.window_start >= timedelta(hours=1):
        account_limit.window_start, account_limit.count = now, 0
    if account_limit.count >= settings.VERIFICATION_ACCOUNT_LIMIT:
        return False
    account_limit.count += 1
    account_limit.save()
    nonce = secrets.token_urlsafe(32)
    token = signing.dumps({"uid": user.pk, "email": user.email, "nonce": nonce}, salt=SALT)
    try:
        link = trusted_origin() + reverse("verify_email") + "#" + token
        context = {"link": link, "hours": settings.VERIFICATION_TTL / 3600}
        message = EmailMultiAlternatives("ISUBÜ Kampüs Rezervasyon Sistemi — e-posta doğrulama", render_to_string("email/verify.txt", context), settings.DEFAULT_FROM_EMAIL, [user.email])
        message.attach_alternative(render_to_string("email/verify.html", context), "text/html")
        if message.send() != 1:
            return False
    except (OSError, ValueError, SMTPException):
        return False
    user.verification_digest = hashlib.sha256(nonce.encode()).hexdigest()
    user.verification_sent_at = now
    user.save(update_fields=["verification_digest", "verification_sent_at"])
    return True


@transaction.atomic
def consume(token):
    if not isinstance(token,str) or len(token)>2048:
        return "Doğrulama bağlantısı geçersiz."
    try:
        data = signing.loads(token, salt=SALT, max_age=settings.VERIFICATION_TTL)
    except signing.SignatureExpired:
        return "Bağlantının süresi doldu. Yeni bir bağlantı isteyin."
    except (signing.BadSignature, TypeError, ValueError):
        return "Doğrulama bağlantısı geçersiz."
    if not isinstance(data, dict) or not isinstance(data.get("uid"), int) or not isinstance(data.get("nonce"), str):
        return "Doğrulama bağlantısı geçersiz."
    user = User.objects.select_for_update().filter(pk=data["uid"], role=User.Role.STUDENT).first()
    if not user or user.email != data.get("email"):
        return "Doğrulama bağlantısı geçersiz."
    if user.email_verified:
        return "Bu bağlantı daha önce kullanıldı. Giriş yapabilirsiniz."
    digest = hashlib.sha256(data["nonce"].encode()).hexdigest()
    if not user.verification_digest or not constant_time_compare(user.verification_digest, digest):
        return "Bağlantı geçersiz veya yenisiyle değiştirilmiş."
    user.email_verified, user.verified_at, user.verification_digest = True, timezone.now(), ""
    user.save(update_fields=["email_verified", "verified_at", "verification_digest"])
    return "E-posta adresiniz doğrulandı. Hesabınız aktifse giriş yapabilirsiniz."


class ResendForm(forms.Form):
    email = forms.EmailField(label="Öğrenci e-posta adresi", max_length=254)


@never_cache
@require_http_methods(["GET", "POST"])
def waiting(request):
    pending_id = request.user.pk if request.user.is_authenticated else request.session.get("verification_pending_user")
    pending = User.objects.filter(pk=pending_id,role=User.Role.STUDENT,is_active=True,email_verified=False).first()
    retry_after = max(0,math.ceil(settings.VERIFICATION_COOLDOWN-(timezone.now()-pending.verification_sent_at).total_seconds())) if pending and pending.verification_sent_at else 0
    form = ResendForm(request.POST if request.method == "POST" else None, initial={"email":pending.email if pending else ""})
    notice = None
    if form.is_valid():
        pending_id = request.user.pk if request.user.is_authenticated else request.session.get("verification_pending_user")
        user_id = User.objects.filter(pk=pending_id, email=form.cleaned_data["email"].strip().lower()).values_list("pk", flat=True).first()
        send_verification(user_id, request.META.get("REMOTE_ADDR"))
        notice = "Adres uygunsa gönderim denendi. Mesaj ulaşmadıysa spam klasörünü kontrol edin ve en az 60 saniye sonra tekrar deneyin."
    if pending and request.method == "POST":
        pending.refresh_from_db()
        retry_after=max(0,math.ceil(settings.VERIFICATION_COOLDOWN-(timezone.now()-pending.verification_sent_at).total_seconds())) if pending.verification_sent_at else 0
    return render(request, "verification.html", {"form": form, "notice": notice, "retry_after": retry_after, "local_mail": settings.EMAIL_BACKEND == "apps.accounts.mailbox.EmailBackend"})


@never_cache
@require_http_methods(["GET", "POST"])
def verify(request):
    notice = consume(request.POST.get("token", "")) if request.method == "POST" else None
    response = render(request, "verification.html", {"confirm": True, "notice": notice, "local_mail": settings.EMAIL_BACKEND == "apps.accounts.mailbox.EmailBackend"})
    response["Referrer-Policy"] = "same-origin"
    return response
