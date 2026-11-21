import time

from cinebot.rag import cards
from cinebot.tools import get_movie

cards()  # abre el índice antes de medir
for attempt in [1, 2]:
    start = time.perf_counter()
    get_movie("El sueño de Teo")
    ms = (time.perf_counter() - start) * 1000
    print(f"Llamada {attempt}: {ms:.3f} ms")
print(get_movie.cache_info())
