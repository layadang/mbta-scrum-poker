from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from poker.models import Room


def index(request):
    rooms = Room.objects.all()

    rooms_dict = {}
    for room in rooms:
        rooms_dict[room.id] = {"room_name": room.room_name, "voter_count": room.vote_set.count()}

    return JsonResponse(rooms_dict)


def detail(request, room_name: str):
    room = get_object_or_404(Room, room_name=room_name)

    room_detail = {"id": room.id, "room_name": room.room_name, "voter_count": room.vote_set.count()}

    return JsonResponse(room_detail)


def results(request, room_name: str):
    room = get_object_or_404(Room, room_name=room_name)
    votes = room.vote_set.all()

    votes_dict = {}
    for vote in votes:
        votes_dict[vote.user_name] = vote.value

    room_results = {
        "id": room.id,
        "room_name": room.room_name,
        "voter_count": room.vote_set.count(),
        "votes": votes_dict,
    }

    return JsonResponse(room_results)


def vote(request, room_name: str, user_name: str, vote_value: int):
    room = get_object_or_404(Room, room_name=room_name)
    room.vote_set.update_or_create(user_name=user_name, value=vote_value)

    return results(request, room_name)
