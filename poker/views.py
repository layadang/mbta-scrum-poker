from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404

from poker.models import Room, Vote


def _get_room_detail(room: Room) -> dict:
    room_detail = {
        "id": room.id,
        "created_at": room.created_at,
        "room_name": room.room_name,
        "is_revealed": room.is_revealed,
        "voter_count": room.vote_set.count(),
        "voted_count": room.vote_set.filter(value__isnull=False).count(),
    }

    return room_detail


def index(request):
    rooms = Room.objects.all()

    rooms_dict = {}
    for room in rooms:
        rooms_dict[room.id] = {
            "created_at": room.created_at,
            "room_name": room.room_name,
        }

    return JsonResponse(rooms_dict, json_dumps_params={"sort_keys": True})


def detail(request, room_name: str):
    room, _ = Room.objects.get_or_create(room_name=room_name)

    room_detail = _get_room_detail(room)

    return JsonResponse(room_detail, json_dumps_params={"sort_keys": True})


def results(request, room_name: str):
    room = get_object_or_404(Room, room_name=room_name)

    room_detail = _get_room_detail(room)

    if not room.is_revealed:
        room_detail["votes"] = "votes not revealed"
        return JsonResponse(room_detail, json_dumps_params={"sort_keys": True})

    votes = room.vote_set.filter()
    votes_dict = {}
    for vote in votes:
        votes_dict[vote.user_name] = vote.value

    room_detail["votes"] = votes_dict

    return JsonResponse(room_detail, json_dumps_params={"sort_keys": True})


def vote_detail(request, room_name: str, user_name: str):
    room = get_object_or_404(Room, room_name=room_name)
    vote, _ = Vote.objects.get_or_create(room=room, user_name=user_name)
    vote.value = None
    vote.save()

    vote_detail = {"room_name": vote.room.room_name, "user_name": vote.user_name, "vote_value": vote.value}

    return JsonResponse(vote_detail, json_dumps_params={"sort_keys": True})


def vote(request, room_name: str, user_name: str, vote_value: int):
    room = get_object_or_404(Room, room_name=room_name)

    accepted_vote_values = [1, 2, 3, 5, 8, 13, 20]

    if vote_value not in accepted_vote_values:
        return HttpResponse(f"Invalid vote: value must be one of {accepted_vote_values}", status=422)

    room.vote_set.update_or_create(user_name=user_name, defaults={"value": vote_value})

    return results(request, room_name)


def reveal(request, room_name: str):
    room = get_object_or_404(Room, room_name=room_name)
    room.is_revealed = True
    room.save()

    return results(request, room_name)


def hide(request, room_name: str):
    room = get_object_or_404(Room, room_name=room_name)
    room.is_revealed = False
    room.save()

    return results(request, room_name)


def reset(request, room_name: str):
    room = get_object_or_404(Room, room_name=room_name)
    room.is_revealed = False

    votes = room.vote_set.all()

    for vote in votes:
        vote.value = None
        vote.save()

    room.save()

    return results(request, room_name)
