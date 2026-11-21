from time import perf_counter

from cinebot.card import movie_card
from cinebot.services import get_services

start = perf_counter()
get_services()
print(f"get_services: {perf_counter() - start:.2f} s")
for movie_id in [1867, 1, 2]:
    start = perf_counter()
    movie_card(movie_id)
    print(f"movie_card({movie_id}): {(perf_counter() - start) * 1000:.0f} ms")
