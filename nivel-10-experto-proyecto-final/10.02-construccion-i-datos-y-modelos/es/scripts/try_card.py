import sys

from cinebot.card import movie_card

card = movie_card(int(sys.argv[1]))
similar = card.pop("similar")
for key, value in card.items():
    print(f"{key:>16}: {value}")
for movie in similar:
    print(f"{'parecida':>16}: {movie['title']} · {movie['genre']} · {movie['rating']}")
