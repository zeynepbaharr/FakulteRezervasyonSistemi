from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.hashers import make_password
from django.db import transaction
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods, require_POST

from .forms import Credentials, Registration
from .models import User

LOGIN_ROLES = {
    User.Role.STUDENT: ("Öğrenci", "Çalışma odası ayırmak veya randevu almak için giriş yapın."),
    User.Role.ACADEMIC: ("Akademisyen", "Yöneticinizin açtığı hesapla ofis saatlerini ve randevuları yönetin."),
    User.Role.ADMIN: ("Yönetici", "Yönetici hesabınızla odaları, fakülteleri ve kullanıcıları yönetin."),
}


@transaction.atomic
def verify_credentials(email, password):
    user = User.objects.select_for_update().filter(email=email.strip().lower()).first()
    failure = "E-posta veya şifre hatalı ya da hesap pasif."
    if user is None or not user.is_active:
        make_password(password)
        return None, failure
    now = timezone.now()
    if user.locked_until and user.locked_until > now:
        return None, "Hesap geçici olarak kilitli. 15 dakika sonra tekrar deneyin."
    if user.locked_until:
        user.locked_until = None
        user.failed_attempts = 0
    if user.check_password(password):
        user.failed_attempts = 0
        user.save(update_fields=["failed_attempts", "locked_until"])
        return user, None
    user.failed_attempts += 1
    if user.failed_attempts >= 5:
        user.locked_until = now + timedelta(minutes=15)
        failure = "Beş hatalı deneme nedeniyle hesap 15 dakika kilitlendi."
    user.save(update_fields=["failed_attempts", "locked_until"])
    return None, failure


@require_http_methods(["GET", "POST"])
def sign_in(request):
    form = Credentials(request.POST if request.method == "POST" else None)
    if form.is_valid():
        user, error = verify_credentials(**form.cleaned_data)
        if user:
            login(request, user)
            if user.role == User.Role.STUDENT and not user.email_verified:
                return redirect("verification_waiting")
            if user.can_manage:
                return redirect("admin:index")
            return redirect("academic_panel" if user.role == User.Role.ACADEMIC else "rooms")
        form.add_error(None, error)
    selected_role = request.GET.get("rol", "")
    return render(request, "auth.html", {"form": form, "title": "Giriş yap", "registration": False,
        "login_roles": LOGIN_ROLES, "selected_role": selected_role, "role_details": LOGIN_ROLES.get(selected_role)})


@require_http_methods(["GET", "POST"])
def register(request):
    form = Registration(request.POST if request.method == "POST" else None)
    user = form.register() if form.is_valid() else None
    if user:
        request.session["verification_pending_user"] = user.pk
        from .verification import send_verification
        if not send_verification(user.pk, request.META.get("REMOTE_ADDR")):
            messages.warning(request,"Doğrulama mesajı şu anda gönderilemedi. Lütfen daha sonra yeniden deneyin.")
        return redirect("verification_waiting")
    return render(request, "auth.html", {"form": form, "title": "Öğrenci kaydı", "registration": True})


@require_POST
def sign_out(request):
    logout(request)
    return redirect("login")


def csrf_failure(request, reason=""):
    return render(request, "403_csrf.html", status=403)
