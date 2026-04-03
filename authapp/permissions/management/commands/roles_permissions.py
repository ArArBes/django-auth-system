from django.core.management.base import BaseCommand, CommandError
from permissions.models import Role, Permission, RolePermission, UserRole
from users.models import User


class Command(BaseCommand):
    def handle(self, *args, **options):
        user_role = Role.objects.get_or_create(
            role_name="user", description="Пользователь"
        )[0]
        moderator_role = Role.objects.get_or_create(
            role_name="moderator", description="Модератор"
        )[0]
        admin_role = Role.objects.get_or_create(
            role_name="admin", description="Администратор"
        )[0]

        profile_read = Permission.objects.get_or_create(
            permission_name="profile:read",
            description="Чтение профиля"
        )[0]
        profile_update = Permission.objects.get_or_create(
            permission_name="profile:update",
            description="Обновление профиля"
        )[0]
        profile_delete = Permission.objects.get_or_create(
            permission_name="profile:delete",
            description="Удаление профиля"
        )[0]

        RolePermission.objects.get_or_create(
            role=user_role, permission=profile_read
        )
        RolePermission.objects.get_or_create(
            role=user_role, permission=profile_update
        )
        RolePermission.objects.get_or_create(
            role=user_role, permission=profile_delete
        )

        RolePermission.objects.get_or_create(
            role=moderator_role, permission=profile_read
        )

        RolePermission.objects.get_or_create(
            role=admin_role, permission=profile_read
        )
        RolePermission.objects.get_or_create(
            role=admin_role, permission=profile_update
        )
        RolePermission.objects.get_or_create(
            role=admin_role, permission=profile_delete
        )

        # admin_user = User.objects.filter(is_superuser=True, is_active=True).first()
        # if admin_user:
        #     UserRole.objects.get_or_create(user=admin_user, role=admin_role)
