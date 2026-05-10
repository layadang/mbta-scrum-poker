import json

from channels.generic.websocket import AsyncWebsocketConsumer


class RoomConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        print("connecting...")
        await self.accept()

    async def disconnect(self, close_code):
        print(f"closing connection with code {close_code}")

    async def receive(self, text_data):

        # text_data_json = json.loads(text_data)
        # message = text_data_json["message"]
        # sender = text_data_json["sender"]

        # print(f"message: {message}", f"sender: {sender}")

        print(text_data)

        await self.send(text_data=json.dumps({"message": "hello from room consumer", "sender": "room consumer"}))
