from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password

from users.models import User
from permissions.models import Role


class ProfileGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'surname', 'email']

    def to_representation(self, instance):
        data = super().to_representation(instance)
        request = self.context.get('request')
        viewer_roles = request.user.role.values_list('role__role_name', flat=True)
        viewer_has_privilege = any(role in ['admin', 'moderator'] for role in viewer_roles)

        if viewer_has_privilege:
            instance_roles = instance.role.values_list('role__role_name', flat=True)
            data['role'] = list(instance_roles) or None
            data['id'] = instance.id

        return data


class ProfileUpdateSerializer(serializers.ModelSerializer):
    old_password = serializers.CharField(write_only=True, required=False)
    password = serializers.CharField(write_only=True, required=False, validators=[validate_password])

    class Meta:
        model = User
        fields = ['username', 'surname', 'email', 'old_password', 'password']
        extra_kwargs = {
            'email': {'validators': []}
        }

    def validate(self, attrs):
        user = self.context['request'].user

        if 'password' in attrs and 'old_password' in attrs:
            if not user.check_password(attrs['old_password']):
                raise serializers.ValidationError({'old_password': 'Неверный старый пароль'})

        if 'email' in attrs:
            email = attrs['email']
            if User.objects.filter(email=email).exclude(id=user.id).exists():
                raise serializers.ValidationError({'email': 'Email уже занят'})

        return attrs

    def update(self, instance, validated_data):
        instance.username = validated_data.get('username', instance.username)
        instance.surname = validated_data.get('surname', instance.surname)
        instance.email = validated_data.get('email', instance.email)

        old_password = validated_data.pop('old_password', None)
        new_password = validated_data.pop('password', None)

        if new_password:
            if not old_password:
                raise serializers.ValidationError({'old_password': 'Необходимо ввести текущий пароль'})
            if old_password and not instance.check_password(old_password):
                raise serializers.ValidationError({
                    'old_password': 'Старый пароль неверный!'
                })

            instance.set_password(new_password)

        instance.save()
        return instance


class ProfileUpdateRoleSerializer(serializers.ModelSerializer):
    role = serializers.ChoiceField(
        choices=Role.ROLE_CHOICES,
        default=Role.MODERATOR,
    )

    class Meta:
        model = User
        fields = ['role']
