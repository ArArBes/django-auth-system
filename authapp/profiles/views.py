from rest_framework.generics import UpdateAPIView, RetrieveAPIView, get_object_or_404
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response

from .serializers import ProfileUpdateSerializer, ProfileGetSerializer, ProfileUpdateRoleSerializer
from .permissions import ProfilePermissions
from permissions.permissions import IsAuthenticatedUser, IsAdmin, IsModerOrAdmin
from users.models import User
from permissions.models import Role, UserRole


class ProfileGetView(RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = ProfileGetSerializer
    permission_classes = [IsAuthenticatedUser, ProfilePermissions]

    def get_object(self):
        pk = self.kwargs.get('pk')

        if not pk:
            obj = self.request.user
        else:
            obj = get_object_or_404(self.queryset, pk=pk)

        self.check_object_permissions(self.request, obj)
        return obj


class ProfileUpdateView(UpdateAPIView):
    serializer_class = ProfileUpdateSerializer
    queryset = User.objects.all()
    permission_classes = [IsAuthenticatedUser, ProfilePermissions]

    def get_object(self):
        pk = self.kwargs.get('pk')

        if not pk:
            obj = self.request.user
        else:
            obj = get_object_or_404(self.queryset, pk=pk)

        self.check_object_permissions(self.request, obj)
        return obj


class ProfileUpdateRoleView(APIView):
    serializer_class = ProfileUpdateRoleSerializer
    permission_classes = [IsAuthenticatedUser, IsModerOrAdmin]

    def patch(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        serializer = ProfileUpdateRoleSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            new_role_name = serializer.validated_data['role']
            role = Role.objects.get(role_name=new_role_name)
            UserRole.objects.update_or_create(
                user=user,
                defaults={"role": role}
            )
            ur = user.role.select_related("role").first()
            if ur:
                role_name = ur.role.role_name
            else:
                role_name = None
            return Response(
                {
                    "message": "Роль пользователя изменена",
                    "user_id": user.id,
                    "role": role_name,
                },
                status=status.HTTP_200_OK
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileDeleteView(APIView):
    permission_classes = [IsAuthenticatedUser, ProfilePermissions]

    def delete(self, request):
        user = request.user

        user.is_active = False
        user.save(update_fields=['is_active'])

        if hasattr(request, 'session_token'):
            request.session_token.delete()

        return Response({
            'message': 'Аккаунт успешно удален. Вы вышли из системы.',
            'action': 'account_deactivated'
        }, status=status.HTTP_204_NO_CONTENT)


class RolePermissionsView(APIView):
    permission_classes = [IsAdmin]

    def get(self, request):
        roles = Role.objects.prefetch_related("rolepermission_set__permission").all()
        data = {
            role.role_name: [
                rp.permission.permission_name
                for rp in role.rolepermission_set.all()
            ]
            for role in roles
        }
        return Response(data, status=status.HTTP_200_OK)
