from django.contrib.auth import get_user_model
from django.core.serializers import serialize
from django.shortcuts import get_object_or_404  # ВИПРАВЛЕНО ТУТ

from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from core.services.email_service import EmailService
from core.services.jwt_service import ActivateToken, JWTService, RecoveryToken

from apps.auth.serializers import EmailSerializer, PasswordSerializer
from apps.user.serializers import UserSerializer

UserModel = get_user_model()


class ActivateUserView(GenericAPIView):
    permission_classes = (AllowAny,)
    authentication_classes = ()

    def patch(self, request, *args, **kwargs):
        token = kwargs.get('token')  # Безпечніше через .get()

        try:
            user = JWTService.verify_token(token, ActivateToken)
            user.is_active = True
            user.save()
            serializer = UserSerializer(user)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)


class RecoveryRequestView(GenericAPIView):
    permission_classes = (AllowAny,)
    authentication_classes = ()  # ТАКОЖ ДОДАЄМО СЮДИ

    def post(self, request, *args, **kwargs):  # Додано request
        serializer = EmailSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # Використовуємо validated_data — це надійніше за .data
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

        try:

            user = JWTService.verify_token(token, RecoveryToken)

            user.set_password(serializer.validated_data['password'])
            user.save()

            return Response(UserSerializer(user).data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)
