from django.db import models

class Room(models.Model):
    room_name = models.CharField(max_length=50)

class Vote(models.Model):
    value = models.IntegerField()
    user_name = models.CharField(max_length=50)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
