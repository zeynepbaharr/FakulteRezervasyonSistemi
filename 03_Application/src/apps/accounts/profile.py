from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseBadRequest
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .forms import CampusPasswordChangeForm, ProfileForm


@login_required
@require_http_methods(["GET", "POST"])
def profile(request):
    user = request.user
    action = request.POST.get("action") if request.method == "POST" else None
    if request.method == "POST" and action not in {"update_profile", "change_password"}:
        return HttpResponseBadRequest("Geçersiz hesap işlemi.")

    profile_form = ProfileForm(request.POST if action == "update_profile" else None, instance=user)
    password_form = CampusPasswordChangeForm(user, request.POST if action == "change_password" else None)

    if profile_form.is_valid():
        updated = profile_form.save(commit=False)
        updated.save(update_fields=["first_name", "last_name"])
        messages.success(request, "Profil bilgileriniz güncellendi.")
        return redirect("profile")

    if password_form.is_valid():
        updated = password_form.save(commit=False)
        updated.save(update_fields=["password"])
        update_session_auth_hash(request, updated)
        messages.success(request, "Şifreniz güncellendi.")
        return redirect("profile")

    return render(request, "accounts/profile.html", {
        "profile_form": profile_form, "password_form": password_form,
    })

