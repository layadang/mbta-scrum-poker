from django.urls import path

from poker.consumers import RoomConsumer

websocket_urlpatterns: list = [
    path("ws/<str:room_slug>/", RoomConsumer.as_asgi()),  # type: ignore[arg-type]
]
