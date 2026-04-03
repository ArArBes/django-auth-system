from rest_framework.permissions import BasePermission, SAFE_METHODS
from permissions.services import get_user_permissions, is_user_role, is_admin_role


class ProfilePermissions(BasePermission):
    message = "Нет прав на доступ к профилю"

    def has_object_permission(self, request, view, obj):
        user = request.user
        perms = get_user_permissions(user)

        is_user = is_user_role(user)
        is_admin = is_admin_role(user)

        if request.method in SAFE_METHODS:
            if "profile:read" not in perms:
                return False
        elif request.method in ("PUT", "PATCH"):
            if "profile:update" not in perms:
                return False
        elif request.method == "DELETE":
            if "profile:delete" not in perms:
                return False

        if request.method in SAFE_METHODS:
            return True

        if request.method in ("PUT", "PATCH", "DELETE"):
            if is_user:
                return obj.id == user.id
            if is_admin:
                return True
            return False

        return False

