from rest_framework.permissions import BasePermission


class IsSchoolManager(BasePermission):
    """دسترسی مدیریتی کلاس‌ها برای مدیر و معاون مدرسه."""

    message = "برای انجام این عملیات دسترسی مدیریتی لازم است."

    allowed_roles = {
        "principal",
        "vice_principal",
    }

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and getattr(request.user, "role", None) in self.allowed_roles
        )