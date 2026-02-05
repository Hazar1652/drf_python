from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from core.services.jwt_service import ActivateToken, JWTService

from apps.user.serializers import UserSerializer


class ActivateUserView(GenericAPIView):
    permission_classes = (AllowAny,)
    authentication_classes = ()

    def patch(self, request, *args, **kwargs):

        token = kwargs['token']

        try:
            user = JWTService.verify_token(token, ActivateToken)
            user.is_active = True
            user.save()
            serializer = UserSerializer(user)
            return Response(serializer.data, status.HTTP_200_OK)
        except Exception as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)
