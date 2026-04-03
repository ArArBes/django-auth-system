from django.contrib.auth.base_user import BaseUserManager
from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email обязателен!')

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('role', 'admin')  # Твоя роль!

        if extra_fields.get('role') != 'admin':
            raise ValueError('Superuser должен иметь role="admin"!')

        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    username = models.CharField(max_length=100, unique=False, blank=True)
    surname = models.CharField(max_length=100, unique=False)
    email = models.EmailField(max_length=100, unique=True)
    is_active = models.BooleanField(
        default=True,
        verbose_name='Статус профиля',
        help_text='Определяет удален ли профиль(при False)'
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.email
