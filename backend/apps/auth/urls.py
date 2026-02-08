from django.urls import path

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import ActivateUserView, RecoveryPasswordView, RecoveryRequestView, SocketTokenView

urlpatterns = [
    path('',TokenObtainPairView.as_view(),name='auth_login'),
    path('/refresh',TokenRefreshView.as_view(),name='auth_refresh'),
    path('/activate/<str:token>', ActivateUserView.as_view(),name='auth_activate'),
    path('/recovery',RecoveryRequestView.as_view(),name='auth_recover' ),
    path('/recovery/<str:token>',RecoveryPasswordView.as_view(),name='auth_recover_by_id' ),
    path('/socket', SocketTokenView.as_view(),name='auth_socket_token'),

]
