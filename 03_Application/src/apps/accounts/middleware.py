from django.shortcuts import redirect
from .models import User
from django.core.exceptions import PermissionDenied
from django.utils.deprecation import MiddlewareMixin


class ManagementRoleMiddleware(MiddlewareMixin):
    def process_view(self, request, view_func, view_args, view_kwargs):
        if request.user.is_authenticated and request.user.role == User.Role.STUDENT and not request.user.email_verified:
            if request.resolver_match.url_name not in {"verification_waiting", "verify_email", "logout", "login"}:
                return redirect("verification_waiting")
        if (request.resolver_match.app_name == "admin" and request.user.is_authenticated
                and (request.resolver_match.url_name or "").startswith("auth_group_") and not request.user.is_superuser):
            raise PermissionDenied
        if request.resolver_match.app_name == "admin" and request.user.is_authenticated and not request.user.can_manage:
            raise PermissionDenied
