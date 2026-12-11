from django.core.exceptions import PermissionDenied

from .models import User


def lock_role(user_id, role):
    """Recheck current account state while holding its transaction lock."""
    user = User.objects.select_for_update().filter(pk=user_id, role=role, is_active=True, is_staff=False).first()
    if user is None or (role == User.Role.STUDENT and not user.email_verified):
        raise PermissionDenied
    return user
