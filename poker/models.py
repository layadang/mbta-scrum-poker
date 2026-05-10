from django.db import models


class Room(models.Model):
    room_name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    is_revealed = models.BooleanField(default=False)

    def __str__(self):
        """Room model string representation"""
        return self.room_name


class Vote(models.Model):
    class VoteValue(models.IntegerChoices):
        # Syntax is CONST = VALUE, LABEL
        ONE = 1, "1"
        TWO = 2, "2"
        THREE = 3, "3"
        FIVE = 5, "5"
        EIGHT = 8, "8"
        THIRTEEN = 13, "13"
        TWENTY = 20, "20"

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["room", "user_name"],
                name="unique_user_per_room",
            )
        ]

    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    value = models.IntegerField(choices=VoteValue, null=True, blank=True)
    user_name = models.CharField(max_length=50)

    def __str__(self):
        """Vote model string representation, vote result"""
        return f"{self.user_name} {self.value}"
