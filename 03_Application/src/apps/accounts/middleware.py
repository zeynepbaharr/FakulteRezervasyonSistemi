from django.core.exceptions import PermissionDenied
from django.utils.deprecation import MiddlewareMixin


class ManagementRoleMiddleware(MiddlewareMixin):
    def process_view(self, request, view_func, view_args, view_kwargs):
        if request.resolver_match.app_name == "admin" and request.user.is_authenticated and not request.user.can_manage:
            raise PermissionDenied
