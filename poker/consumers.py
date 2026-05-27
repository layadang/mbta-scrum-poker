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

        message_to_send: dict = {
            "type": "room_message",
            "message": message,
            "sender": sender,
            "message_type": message_type,
        }

        slug = self.room_slug

        if message_type == "vote":
            room_reveal_state = await self.get_revealed_state(slug)
            message_to_send.update({"is_revealed": room_reveal_state})
            await self.save_vote_item(sender, message, slug)

        if message_type == "reveal":
            revealed = await self.reveal_room_vote(slug)
            votes = await self.get_all_votes(slug)
            message_to_send.update({"message": revealed, "votes": votes})
            print(votes)

        if message_type == "reset":
            await self.reset_vote_items(slug)

        if message_type == "kick":
            to_kick = data.get("to_kick")
            message_to_send.update({"to_kick": to_kick})
            await self.remove_vote_item(slug, to_kick)

        await self.channel_layer.group_send(group=self.room_group_name, message=message_to_send)

    async def room_message(self, event):
        await self.send(text_data=json.dumps(event))

    @database_sync_to_async
    def reset_all_vote_items(self, slug):
        room = Room.objects.get(slug=slug)
        room.is_revealed = False
        room.vote_set.update(value=None)
        room.save()

        return room

    @database_sync_to_async
    def create_vote_item(self, sender, message, slug):
        room = Room.objects.get(slug=slug)
        try:
            vote_value = int(message)
        except (TypeError, ValueError):
            return
        vote, _ = room.vote_set.update_or_create(user_name=sender, room=room, defaults={"value": vote_value})

        return vote

    @database_sync_to_async
    def get_room_revealed_state(self, slug):
        room = Room.objects.get(slug=slug)
        return room.is_revealed

    @database_sync_to_async
    def reveal_all_vote_items(self, slug):
        room = Room.objects.get(slug=slug)
        room.is_revealed = not room.is_revealed
        room.save()
        return room.is_revealed

    @database_sync_to_async
    def remove_vote(self, slug, user_to_kick):
        room = Room.objects.get(slug=slug)
        vote = room.vote_set.get(user_name=user_to_kick)
        vote.delete()

    @database_sync_to_async
    def get_votes(self, slug):
        room = Room.objects.get(slug=slug)

        return {vote.user_name: vote.value for vote in room.vote_set.all()}

    async def reveal_room_vote(self, slug):
        return await self.reveal_all_vote_items(slug)

    async def get_revealed_state(self, slug):
        return await self.get_room_revealed_state(slug)

    async def reset_vote_items(self, slug):
        return await self.reset_all_vote_items(slug)

    async def save_vote_item(self, sender, message, slug):
        await self.create_vote_item(sender, message, slug)

    async def remove_vote_item(self, slug, user_to_kick):
        await self.remove_vote(slug, user_to_kick)

    async def get_all_votes(self, slug):
        return await self.get_votes(slug)


class IndexConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()
        await self.send(text_data=json.dumps({"message": "connected directly"}))

    async def receive(self, text_data):
        data: dict = json.loads(text_data)

        room_name = data.get("message")
        user_name = data.get("sender")
        message_type = data.get("message_type")

        room_obj = await self.get_or_create_room(room_name)

        room_slug = room_obj.slug

        room_group_name = f"group-{room_slug}"

        await self.channel_layer.group_send(
            group=room_group_name,
            message={
                "type": "room_message",
                "message": room_name,
                "sender": user_name,
                "message_type": message_type,
            },
        )

    async def room_message(self, event):
        await self.send(text_data=json.dumps(event))

    async def disconnect(self, close_code):
        pass

    @database_sync_to_async
    def get_or_create_room(self, room_name):
        room_obj, _ = Room.objects.get_or_create(room_name=room_name)
        return room_obj
