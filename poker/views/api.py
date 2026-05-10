from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_GET, require_http_methods, require_POST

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


def _get_results_data(room: Room) -> dict:
    room_detail = _get_room_detail(room)

    if not room.is_revealed:
        room_detail["votes"] = "votes not revealed"
        return room_detail

    room_detail["votes"] = {vote.user_name: vote.value for vote in room.vote_set.all()}

    return room_detail


@require_GET
def index(request):
    rooms = Room.objects.all()

    rooms_dict = {}
    for room in rooms:
        rooms_dict[room.id] = {
            "created_at": room.created_at,
            "room_name": room.room_name,
        }

    return JsonResponse(rooms_dict, json_dumps_params={"sort_keys": True})


@require_http_methods(["GET", "POST"])
def detail(request, room_name: str):
    room, _ = Room.objects.get_or_create(room_name=room_name)

    room_detail = _get_room_detail(room)

    return JsonResponse(room_detail, json_dumps_params={"sort_keys": True})


@require_GET
def results(request, room_name: str):
    room = get_object_or_404(Room, room_name=room_name)
    return JsonResponse(_get_results_data(room), json_dumps_params={"sort_keys": True})


@require_POST
def vote_detail(request, room_name: str, user_name: str):
    room = get_object_or_404(Room, room_name=room_name)
    vote, _ = Vote.objects.get_or_create(room=room, user_name=user_name)
    vote.value = None
    vote.save()

    vote_detail = {"room_name": vote.room.room_name, "user_name": vote.user_name, "vote_value": vote.value}

    return JsonResponse(vote_detail, json_dumps_params={"sort_keys": True})


@require_POST
def vote(request, room_name: str, user_name: str, vote_value: int):
    room = get_object_or_404(Room, room_name=room_name)

    if vote_value not in Vote.VoteValue.values:
        return HttpResponse(f"Invalid vote: value must be one of {Vote.VoteValue.values}", status=422)

    room.vote_set.update_or_create(user_name=user_name, defaults={"value": vote_value})

    return results(request, room_name)


@require_POST
def remove_voter(request, room_name: str, user_name):
    room = get_object_or_404(Room, room_name=room_name)
    room.vote_set.filter(user_name=user_name).delete()
    return JsonResponse(_get_results_data(room), json_dumps_params={"sort_keys": True})


@require_POST
def reveal(request, room_name: str):
    room = get_object_or_404(Room, room_name=room_name)
    room.is_revealed = True
    room.save()

    return JsonResponse(_get_results_data(room), json_dumps_params={"sort_keys": True})


@require_POST
def hide(request, room_name: str):
    room = get_object_or_404(Room, room_name=room_name)
    room.is_revealed = False
    room.save()

    return JsonResponse(_get_results_data(room), json_dumps_params={"sort_keys": True})


@require_POST
def reset(request, room_name: str):
    room = get_object_or_404(Room, room_name=room_name)
    room.is_revealed = False

    room.vote_set.all().update(value=None)

    room.save()

    return JsonResponse(_get_results_data(room), json_dumps_params={"sort_keys": True})
