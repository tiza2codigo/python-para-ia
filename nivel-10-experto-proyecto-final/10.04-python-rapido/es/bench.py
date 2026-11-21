import time

from cinebot.tools import similar_to

start = time.perf_counter()
similar_to("El sueño de Teo")
first = time.perf_counter() - start

start = time.perf_counter()
for _ in range(100):
    similar_to("El sueño de Teo")
rest = (time.perf_counter() - start) / 100

print(f"Primera llamada: {first * 1000:6.1f} ms")
print(f"Las siguientes:  {rest * 1000:6.1f} ms")
print(similar_to("El sueño de Teo"))
