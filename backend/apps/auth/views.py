from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from core.services.email_service import EmailService
from core.services.jwt_service import ActivateToken, JWTService, RecoveryToken, SocketToken
from rest_framework_simplejwt.authentication import JWTAuthentication

from apps.auth.serializers import EmailSerializer, PasswordSerializer
from apps.user.serializers import UserSerializer

UserModel = get_user_model()


class ActivateUserView(GenericAPIView):
    permission_classes = (AllowAny,)
    authentication_classes = ()

    def patch(self, request, *args, **kwargs):
        token = kwargs.get('token')
        user = JWTService.verify_token(token, ActivateToken)

        user.is_active = True
        user.save()

        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)


class RecoveryRequestView(GenericAPIView):
    permission_classes = (AllowAny,)
    authentication_classes = ()

    def post(self, request, *args, **kwargs):
        serializer = EmailSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        user = get_object_or_404(UserModel, email=email)

        EmailService.recovery(user)
        return Response({'details': 'link sent to email'}, status=status.HTTP_200_OK)


class RecoveryPasswordView(GenericAPIView):
    permission_classes = (AllowAny,)
    authentication_classes = ()

    def patch(self, request, *args, **kwargs):
        serializer = PasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        token = kwargs.get('token')
        user = JWTService.verify_token(token, RecoveryToken)

        user.set_password(serializer.validated_data['password'])
        user.save()

        return Response(UserSerializer(user).data, status=status.HTTP_200_OK)

class SocketTokenView(GenericAPIView):
    # Явно вказуємо аутентифікацію для усунення помилок
    authentication_classes = (JWTAuthentication,)
    permission_classes = (IsAuthenticated,)

    def get(self, request, *args, **kwargs):
        # request.user тепер буде доступний завдяки Middleware та JWTAuthentication
        token = JWTService.create_token(user=request.user, token_class=SocketToken)
        return Response({'token': str(token)}, status=status.HTTP_200_OK)