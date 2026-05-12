from django.urls import path

from poker.views import api, ui

app_name = "poker"

urlpatterns = [
    #################################
    ####     API url patterns    ####
    #################################
    # GET api/poker/
    path("api/", api.index, name="index"),
    # GET api/poker/<room_name>/results/
    path("api/<str:room_name>/results/", api.results, name="results"),
    # POST api/poker/<room_name>/reveal/
    path("api/<str:room_name>/reveal/", api.reveal, name="reveal"),
    # POST api/poker/<room_name>/hide/
    path("api/<str:room_name>/hide/", api.hide, name="hide"),
    # POST api/poker/<room_name>/reset/
    path("api/<str:room_name>/reset/", api.reset, name="reset"),
    # POST api/poker/<room_name>/remove/<user_name>/
    path("api/<str:room_name>/remove/<str:user_name>/", api.remove_voter, name="remove voter"),
    # POST api/poker/<room_name>/vote/<user_name>/
    path("api/<str:room_name>/vote/<str:user_name>/", api.vote_detail, name="vote detail"),
    # POST api/poker/<room_name>/vote/<user_name>/<vote_value>/
    path("api/<str:room_name>/vote/<str:user_name>/<int:vote_value>/", api.vote, name="vote"),
    # POST/GET api/poker/<room_name>/
    path("api/<str:room_name>/", api.detail, name="detail"),
    #################################
    ####     UI url patterns     ####
    #################################
    path("", ui.index, name="ui main index"),
    path("room/<str:room_slug>/", ui.room, name="room"),
]
