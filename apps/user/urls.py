from django.urls import path

from apps.user.views import BlockUserView, UnBlockUserView, UserListCreateAPIView, UserToAdmin

urlpatterns = [
    path('', UserListCreateAPIView.as_view(), name='user_list_create'),
    path('/<int:pk>/block', BlockUserView.as_view(), name='block_user'),
    path('/<int:pk>/unblock', UnBlockUserView.as_view(), name='unblock_user'),
    path('/<int:pk>/to_admin', UserToAdmin.as_view(), name='admin_user'),
]