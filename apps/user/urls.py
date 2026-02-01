from django.urls import path

from apps.user.views import UserListCreateAPIView

urlpatterns = [
    path('', UserListCreateAPIView.as_view(), name='user_list_create'),
]