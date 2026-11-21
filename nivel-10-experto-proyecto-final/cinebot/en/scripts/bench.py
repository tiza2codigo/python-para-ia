import time

from cinebot.tools import similar_to

start = time.perf_counter()
similar_to("Teo's Dream")
first = time.perf_counter() - start

start = time.perf_counter()
for _ in range(100):
    similar_to("Teo's Dream")
rest = (time.perf_counter() - start) / 100

print(f"First call: {first * 1000:6.1f} ms")
print(f"After that: {rest * 1000:6.1f} ms")
print(similar_to("Teo's Dream"))
