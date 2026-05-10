from django.shortcuts import redirect, render
from django.urls import reverse

from poker.models import Room, Vote


def index(request):
    if request.method == "POST":
        room_name = request.POST.get("room_name")
        user_name = request.POST.get("user_name")

        room, _ = Room.objects.get_or_create(room_name=room_name)

        Vote.objects.get_or_create(
            room=room,
            user_name=user_name,
        )

        request.session["user_name"] = user_name

        return redirect(reverse("poker:room", args=[room_name]))

    return render(request, "poker/index.html")


def room(request, room_name: str):
    room, _ = Room.objects.get_or_create(room_name=room_name)

    votes = room.vote_set.all()

    user_name = request.session.get("user_name")

    context = {
        "room": room,
        "votes": votes,
        "user_name": user_name,
    }

    return render(request, "poker/room.html", context)
