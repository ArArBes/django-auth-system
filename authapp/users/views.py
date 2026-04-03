from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenRefreshView

from .serializers import RegisterSerializer, LoginSerializer, LogoutSerializer
from .services import get_token_pare_for_user
from permissions.permissions import IsAuthenticatedUser

class RegistrationView(APIView):
    serializer_class = RegisterSerializer

    def post(self, request):
        data = request.data
        serializer = self.serializer_class(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        user = serializer.save()
        tokens = get_token_pare_for_user(user)
        return Response({
            "message": "Вы успешно зарегистрированы",
            "access_token": tokens.access_token,
            "refresh_token": tokens.refresh_token
        }, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    serializer_class = LoginSerializer
    permission_classes = []

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        tokens = get_token_pare_for_user(serializer.validated_data)

        return Response({
            "message": "Вы успешно вошли в систему",
            "access_token": tokens.access_token,
            "refresh_token": tokens.refresh_token
        }, status=status.HTTP_200_OK)


class LogoutView(APIView):
    permission_classes = [IsAuthenticatedUser]
    serializer_class = LogoutSerializer

    def post(self, request):
        serializer = LogoutSerializer(data=request.data)

        if serializer.is_valid():
            refresh_token = RefreshToken(serializer.validated_data['refresh'])
            refresh_token.blacklist()

            return Response(
                {"message": "Успешный logout"},
                status=status.HTTP_204_NO_CONTENT
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CustomTokenRefreshView(TokenRefreshView):
    pass

