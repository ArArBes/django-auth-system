from rest_framework.permissions import BasePermission
from .services import is_admin_role, is_moderator_role


class IsAuthenticatedUser(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return is_admin_role(user)

    def has_object_permission(self, request, view, obj):
        user = request.user
        return is_admin_role(user)


class IsModerOrAdmin(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return is_moderator_role(user) or is_admin_role(user)

    def has_object_permission(self, request, view, obj):
        user = request.user
        return is_moderator_role(user) or is_admin_role(user)
