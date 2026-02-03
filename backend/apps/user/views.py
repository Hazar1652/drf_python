from django.contrib.auth import get_user_model

from rest_framework import status
from rest_framework.generics import GenericAPIView, ListCreateAPIView
from rest_framework.response import Response

from apps.user.serializers import UserSerializer

UserModel = get_user_model()


class UserListCreateAPIView(ListCreateAPIView):
    queryset = UserModel.objects.all()
    serializer_class = UserSerializer


class BlockUserView(GenericAPIView):
    # queryset = UserModel.objects.all()
    def get_queryset(self):
        return UserModel.objects.exclude(id=self.request.user.id)

    def patch(self, request, *args, **kwargs):
        user = self.get_object()
        if user.is_active:
            user.is_active = False
            user.save()
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)


class UnBlockUserView(GenericAPIView):
    def get_queryset(self):
        return UserModel.objects.all()

    def patch(self, request, *args, **kwargs):
        user = self.get_object()
        if not user.is_active:
            user.is_active = True
            user.save()
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)


class UserToAdmin(GenericAPIView):
    serializer_class = UserSerializer

    def get_queryset(self):
        return UserModel.objects.all()

    def patch(self, request, *args, **kwargs):
        user = self.get_object()

        user.is_staff = True
        user.is_superuser = True
        user.save()

        serializer = self.get_serializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)
