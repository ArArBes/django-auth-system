from django.db import models

from users.models import User


class Role(models.Model):
    USER = 'user'
    MODERATOR = 'moderator'
    ADMIN = 'admin'

    ROLE_CHOICES = [
        (USER, 'user'),
        (MODERATOR, 'moderator'),
        (ADMIN, 'admin'),
    ]

    role_name = models.CharField(max_length=30, choices=ROLE_CHOICES)
    description = models.TextField()

    def __str__(self):
        return self.role_name


class Permission(models.Model):
    permission_name = models.CharField(max_length=30)
    description = models.TextField()

    def __str__(self):
        return self.permission_name


class RolePermission(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)


class UserRole(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="role")
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
