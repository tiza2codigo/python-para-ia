import time

from cinebot.rag import cards
from cinebot.tools import get_movie

cards()  # open the index before timing
for attempt in [1, 2]:
    start = time.perf_counter()
    get_movie("Teo's Dream")
    ms = (time.perf_counter() - start) * 1000
    print(f"Call {attempt}: {ms:.3f} ms")
print(get_movie.cache_info())
