from django.urls import re_path

from . import consumers

# WebSocket路由配置
websocket_urlpatterns = [
    re_path(r'ws/rooms/(?P<room_name>\w+)/$', consumers.ChatConsumer.as_asgi()),
]