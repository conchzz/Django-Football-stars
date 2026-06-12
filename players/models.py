from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse


class Club(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=80)
    city = models.CharField(max_length=80)
    founded_year = models.PositiveIntegerField()
    logo_url = models.URLField(blank=True)

    def __str__(self):
        return self.name


class Position(models.Model):
    name = models.CharField(max_length=50)
    short_name = models.CharField(max_length=10)

    def __str__(self):
        return self.name


class Player(models.Model):
    FOOT_CHOICES = [
        ("left", "Left foot"),
        ("right", "Right foot"),
        ("both", "Both feet"),
    ]

    STATUS_CHOICES = [
        ("active", "Active"),
        ("injured", "Injured"),
        ("retired", "Retired"),
    ]

    name = models.CharField(max_length=100)
    nationality = models.CharField(max_length=80)
    birth_date = models.DateField()
    shirt_number = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(99)]
    )
    market_value = models.DecimalField(max_digits=8, decimal_places=2)
    is_featured = models.BooleanField(default=False)
    dominant_foot = models.CharField(max_length=10, choices=FOOT_CHOICES)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")
    photo_url = models.CharField(max_length=300, blank=True)
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name="players")
    positions = models.ManyToManyField(Position, related_name="players")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("player_detail", args=[self.pk])


class PlayerProfile(models.Model):
    player = models.OneToOneField(
        Player, on_delete=models.CASCADE, related_name="profile"
    )
    height_cm = models.PositiveIntegerField()
    weight_kg = models.PositiveIntegerField()
    debut_date = models.DateField()
    biography = models.TextField()

    def __str__(self):
        return f"Profile of {self.player.name}"
