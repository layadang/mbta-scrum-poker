from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404

from poker.models import Room


def index(request):
    rooms = Room.objects.all()

    rooms_dict = {}
    for room in rooms:
        rooms_dict[room.id] = {"room_name": room.room_name, "voter_count": room.vote_set.count()}

    return JsonResponse(rooms_dict, json_dumps_params={"sort_keys": True})


def detail(request, room_name: str):
    room = get_object_or_404(Room, room_name=room_name)

    room_detail = {
        "id": room.id,
        "created_at": room.created_at,
        "is_revealed": room.is_revealed,
        "room_name": room.room_name,
        "voter_count": room.vote_set.count(),
    }

    return JsonResponse(room_detail, json_dumps_params={"sort_keys": True})


def results(request, room_name: str):
    room_details = detail(request, room_name)
    room = get_object_or_404(Room, room_name=room_name)
    votes = room.vote_set.all()

    votes_dict = {}
    for vote in votes:
        votes_dict[vote.user_name] = vote.value

    room_details = detail(request, room_name)
    room_details["votes"] = votes_dict

    return JsonResponse(room_details, json_dumps_params={"sort_keys": True})


def vote(request, room_name: str, user_name: str, vote_value: int):
    room = get_object_or_404(Room, room_name=room_name)

    accepted_vote_values = [1, 2, 3, 5, 8, 13, 20]

    if vote_value not in accepted_vote_values:
        return HttpResponse(f"Invalid vote: value must be one of {accepted_vote_values}", status=422)

    room.vote_set.update_or_create(user_name=user_name, value=vote_value)

    return results(request, room_name)
