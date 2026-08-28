from django.shortcuts import render
from boardgamegeek import BGGClient
import json

# Create your views here.
def discover(request):
    board_games = {
        'Top-selling': [
            {'name': 'Exploding Kittens', 'image':'/static/bg_images/Exploding_Kittens.png'},
            {'name': 'Unmatched', 'image':'/static/bg_images/unmatched.png'},
            {'name': 'Sky Team', 'image':'/static/bg_images/sky_team.png'},
            {'name': 'Harmonies', 'image':'/static/bg_images/harmonies.png'},
            {'name': 'Power Grid', 'image':'/static/bg_images/power_grid.png'},
            {'name': 'Deception', 'image':'/static/bg_images/deception.png'},
            {'name': 'Catan', 'image':'/static/bg_images/catan.png'},
        ],
        'New': [
            {'name': 'Emberleaf', 'image':'/static/bg_images/emberleaf.png'},
            {'name': 'Flamecraft', 'image':'/static/bg_images/flamecraft.png'},
            {'name': 'The Search for Planet X', 'image':'/static/bg_images/planet_x.png'},
            {'name': 'Spicy', 'image':'/static/bg_images/spicy.png'},
            {'name': 'Unmatched', 'image':'/static/bg_images/unmatched.png'},
        ],
        'Recommended': [
            {'name': 'Cities', 'image':'/static/bg_images/cities.png'},
            {'name': 'The Search for Planet X', 'image':'/static/bg_images/planet_x.png'},
            {'name': 'Spicy', 'image':'/static/bg_images/spicy.png'},
            {'name': 'Power Grid', 'image':'/static/bg_images/power_grid.png'},
            {'name': 'The Gang', 'image':'/static/bg_images/the_gang.png'},
            {'name': 'Unmatched', 'image':'/static/bg_images/unmatched.png'},
            {'name': 'Sky Team', 'image':'/static/bg_images/sky_team.png'},
        ]
    }
    # bgg = BGGClient(access_token="YOUR_ACCESS_TOKEN")
    # game = bgg.game("Catan")

    # print(f"Title: {game.name}")
    # print(f"Year Published: {game.year}")
    # print(f"Average Rating: {game.rating_average}")
    return render(request, 'discover.html', {"board_games": board_games})
