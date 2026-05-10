import json

from channels.generic.websocket import AsyncWebsocketConsumer


class RoomConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        print("connecting...")
        self.room_slug = self.scope["url_route"]["kwargs"]["room_slug"]
        self.room_group_name = f"group-{self.room_slug}"

        await self.channel_layer.group_add(group=self.room_group_name, channel=self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        print(f"closing connection with code: {close_code}")
        self.channel_layer.group_discard(group=self.room_group_name, channel=self.channel_name)

    async def receive(self, text_data):

        text_data_json = json.loads(text_data)
        message = text_data_json["message"]
        sender = text_data_json["sender"]

        print(f"message: {message}", f"sender: {sender}")

        await self.channel_layer.group_send(
            group=self.room_group_name,
            message={
                "type": "room_message",
                "message": message,
                "sender": sender,
            },
        )

    async def room_message(self, event):
        message = event["message"]
        sender = event["sender"]
        await self.send(text_data=json.dumps({"message": message, "sender": sender}))
