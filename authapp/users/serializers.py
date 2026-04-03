from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User
from permissions.models import Role, UserRole


class RegisterSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ('username', 'surname', 'email', 'password', 'confirm_password')

    def validate(self, attrs):
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError("Пароли не совпадают")
        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password', None)
        validated_data['password'] = make_password(validated_data['password'])
        user = User.objects.create(**validated_data)
        default_role = Role.objects.get(role_name='user')
        UserRole.objects.create(user=user, role=default_role)
        return user


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()

    def validate(self, attrs):
        user = User.objects.filter(email=attrs['email']).first()

        if not user:
            raise serializers.ValidationError("Пользователь не найден")
        if not user.is_active:
            raise serializers.ValidationError('Пользователь неактивен')

        if not user.check_password(attrs['password']):
            raise serializers.ValidationError("Неверный пароль")

        return user


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate_refresh(self, value):
        try:
            RefreshToken(value)
            return value
        except:
            raise serializers.ValidationError("Неверный refresh токен")
