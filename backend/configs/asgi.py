from django.core.asgi import get_asgi_application

from channels.routing import ProtocolTypeRouter, URLRouter
from configs.routing import websocket_urlpatterns
from core.middleware.socket_midddleware import AuthSocketMiddleware

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthSocketMiddleware(
        URLRouter(websocket_urlpatterns)
    ),
})
