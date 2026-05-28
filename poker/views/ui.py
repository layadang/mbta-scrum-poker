from django.core.exceptions import MultipleObjectsReturned
from django.db import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from poker.models import Room, Vote


def index(request):
    if request.method == "POST":
        room_name = request.POST.get("room_name").strip()
        user_name = request.POST.get("user_name").strip()
        action = request.POST.get("action")

        try:
            room, _ = Room.objects.get_or_create(room_name=room_name)
        except (MultipleObjectsReturned, IntegrityError):
            error_message = {"error_message": "Internal database error, please try again."}
            return render(request, "poker/index.html", error_message)

        request.session["user_name"] = user_name
        request.session["mode"] = action

        if action == "spectate":
            request.session.pop("user_name")
            return redirect(reverse("poker:room", args=[room.slug]))

        if not user_name:
            error_message = {"error_message": "Nickname is required to vote"}
            return render(request, "poker/index.html", error_message)

        try:
            Vote.objects.get_or_create(
                room=room,
                user_name=user_name,
            )
        except MultipleObjectsReturned:
            error_message = {"error_message": "Nickname already taken in room"}
            return render(request, "poker/index.html", error_message)
        except IntegrityError:
            error_message = {"error_message": "Internal database error"}
            return render(request, "poker/index.html", error_message)

        return redirect(reverse("poker:room", args=[room.slug]))

    return render(request, "poker/index.html")


def room(request, room_slug: str):
    room = get_object_or_404(Room, slug=room_slug)

    votes = room.vote_set.all()

    user_name = request.session.get("user_name")

    context = {
        "mode": request.session.get("mode"),
        "room": room,
        "user_name": user_name,
        "vote_choices": Vote.VoteValue.values,
        "votes": votes,
    }

    if (request.method == "POST") and (request.POST.get("action") == "exit"):
        if user_name is not None:
            room.vote_set.filter(user_name=user_name).delete()
        return redirect(reverse("poker:ui main index"))

    return render(request, "poker/room.html", context)
