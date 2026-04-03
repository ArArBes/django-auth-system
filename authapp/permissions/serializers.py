from rest_framework import serializers
from .models import Role, Permission

class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ("permission_name", "description")

class RoleSerializer(serializers.ModelSerializer):
    permissions = serializers.SerializerMethodField()

    class Meta:
        model = Role
        fields = ("role_name", "permissions", "description")

    def get_permissions(self, obj):
        return [rp.permission.permission_name for rp in obj.rolepermission_set.all()]