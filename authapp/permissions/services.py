from .models import RolePermission, UserRole


def get_user_permissions(user):
    if not user.is_authenticated:
        return set()

    qs = RolePermission.objects.filter(
        role__userrole__user=user
    )

    return set(qs.values_list("permission__permission_name", flat=True))


def get_user_roles(user):
    if not user.is_authenticated:
        return set()
    return set(
        UserRole.objects.filter(user=user)
        .select_related("role")
        .values_list("role__role_name", flat=True)
    )


def is_user_role(user):
    roles = get_user_roles(user)
    return "user" in roles


def is_admin_role(user):
    roles = get_user_roles(user)
    return "admin" in roles


def is_moderator_role(user):
    roles = get_user_roles(user)
    return "moderator" in roles
