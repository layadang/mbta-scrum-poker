from django.urls import path

from . import views

urlpatterns = [
    # GET /poker/
    path("", views.index, name="index"),
    # POST /poker/<room_name>/
    path("<str:room_name>/", views.detail, name="detail"),
    # GET /poker/<room_name>/results/
    path("<str:room_name>/results/", views.results, name="results"),
    # POST /poker/<room_name>/reveal/
    path("<str:room_name>/reveal/", views.reveal, name="reveal"),
    # POST /poker/<room_name>/hide/
    path("<str:room_name>/hide/", views.hide, name="hide"),
    # POST /poker/<room_name>/reset/
    path("<str:room_name>/reset/", views.reset, name="reset"),
    # POST /poker/<room_name>/vote/<user_name>/
    path("<str:room_name>/vote/<str:user_name>/", views.vote_detail, name="vote detail"),
    # POST /poker/<room_name>/vote/<user_name>/<vote_value>/
    path("<str:room_name>/vote/<str:user_name>/<int:vote_value>/", views.vote, name="vote"),
]
