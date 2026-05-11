from django.urls import path

from poker.consumers import IndexConsumer, RoomConsumer

websocket_urlpatterns: list = [
    path("ws/index/", IndexConsumer.as_asgi()),  # type: ignore[arg-type]
    path("ws/room/<str:room_slug>/", RoomConsumer.as_asgi()),  # type: ignore[arg-type]
]
