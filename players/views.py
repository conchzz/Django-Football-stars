from django.shortcuts import get_object_or_404, redirect, render

from .forms import PlayerForm, PlayerProfileForm
from .models import Club, Player, Position


def home(request):
    context = {
        "player_count": Player.objects.count(),
        "club_count": Club.objects.count(),
        "position_count": Position.objects.count(),
        "featured_players": Player.objects.filter(is_featured=True)
        .select_related("club")
        .prefetch_related("positions")[:3],
    }
    return render(request, "players/home.html", context)


def player_list(request):
    players = Player.objects.select_related("club").prefetch_related("positions")
    return render(request, "players/player_list.html", {"players": players})


def player_detail(request, pk):
    player = get_object_or_404(
        Player.objects.select_related("club").prefetch_related("positions"), pk=pk
    )
    return render(request, "players/player_detail.html", {"player": player})


def player_create(request):
    if request.method == "POST":
        player_form = PlayerForm(request.POST)
        profile_form = PlayerProfileForm(request.POST)
        if player_form.is_valid() and profile_form.is_valid():
            player = player_form.save()
            profile = profile_form.save(commit=False)
            profile.player = player
            profile.save()
            return redirect("player_detail", pk=player.pk)
    else:
        player_form = PlayerForm()
        profile_form = PlayerProfileForm()

    return render(
        request,
        "players/player_form.html",
        {"player_form": player_form, "profile_form": profile_form},
    )


def player_delete(request, pk):
    player = get_object_or_404(Player, pk=pk)
    if request.method == "POST":
        player.delete()
        return redirect("player_list")
    return render(request, "players/player_confirm_delete.html", {"player": player})
