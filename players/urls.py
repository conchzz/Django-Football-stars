from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("players/", views.player_list, name="player_list"),
    path("players/add/", views.player_create, name="player_create"),
    path("players/<int:pk>/", views.player_detail, name="player_detail"),
    path("players/<int:pk>/delete/", views.player_delete, name="player_delete"),
]
