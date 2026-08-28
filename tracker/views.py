from django.shortcuts import render
from boardgamegeek import BGGClient

# Create your views here.
def discover(request):

    # bgg = BGGClient(access_token="YOUR_ACCESS_TOKEN")
    # game = bgg.game("Catan")

    # print(f"Title: {game.name}")
    # print(f"Year Published: {game.year}")
    # print(f"Average Rating: {game.rating_average}")
    return render(request, 'discover.html', {'bgg': bgg})
