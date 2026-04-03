from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from users.models import User
from permissions.models import Role, UserRole


class Command(BaseCommand):
    def handle(self, *args, **options):
        user_role = Role.objects.get_or_create(
            role_name="user",
            description="Обычный пользователь"
        )[0]
        moderator_role = Role.objects.get_or_create(
            role_name="moderator",
            description="Модератор"
        )[0]
        admin_role = Role.objects.get_or_create(
            role_name="admin",
            description="Администратор"
        )[0]

        user1 = User.objects.get_or_create(
            email="user1@example.com",
            defaults={
                "username": "user1",
                "password": make_password("password"),
                "is_active": True
            }
        )[0]
        moderator1 = User.objects.get_or_create(
            email="moderator1@example.com",
            defaults={
                "username": "moderator1",
                "password": make_password("password"),
                "is_active": True
            }
        )[0]
        admin1 = User.objects.get_or_create(
            email="admin1@example.com",
            defaults={
                "username": "admin1",
                "password": make_password("password"),
                "is_active": True
            }
        )[0]

        UserRole.objects.get_or_create(user=user1, role=user_role)
        UserRole.objects.get_or_create(user=moderator1, role=moderator_role)
        UserRole.objects.get_or_create(user=admin1, role=admin_role)
