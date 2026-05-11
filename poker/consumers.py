import json

from channels.db import database_sync_to_async
from channels.generic.websocket import AsyncWebsocketConsumer

from poker.models import Room


class RoomConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_slug = self.scope["url_route"]["kwargs"]["room_slug"]
        self.room_group_name = f"group-{self.room_slug}"

        await self.channel_layer.group_add(group=self.room_group_name, channel=self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(group=self.room_group_name, channel=self.channel_name)

    async def receive(self, text_data):
        data: dict = json.loads(text_data)

        if not isinstance(data, dict):
            raise ValueError("Expected to receive JSON object")

        message = data.get("message")
        sender = data.get("sender")
        message_type = data.get("message_type")

        slug = self.room_slug

        if message_type == "vote":
            await self.save_vote_item(sender, message, slug)

        await self.channel_layer.group_send(
            group=self.room_group_name,
            message={
                "type": "room_message",
                "message": message,
                "sender": sender,
                "message_type": message_type,
            },
        )

    async def room_message(self, event):
        await self.send(text_data=json.dumps(event))

    @database_sync_to_async
    def create_vote_item(self, sender, message, slug):
        room = Room.objects.get(slug=slug)

        vote, _ = room.vote_set.update_or_create(user_name=sender, room=room, defaults={"value": int(message)})

        return vote

    async def save_vote_item(self, sender, message, slug):
        await self.create_vote_item(sender, message, slug)


class IndexConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        print("Connected from index!!")
        await self.accept()
        await self.send(text_data=json.dumps({"message": "connected directly"}))

    async def receive(self, text_data):
        data: dict = json.loads(text_data)

        message = data.get("message")
        # sender = data.get("sender")
        # message_type = data.get("message_type")

        print(data)

        await self.send(text_data=json.dumps({"response": f"Server received: {message}"}))

    async def disconnect(self, close_code):
        pass
