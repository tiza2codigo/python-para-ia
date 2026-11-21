import time

from cinebot.rag import build_index, search

start = time.perf_counter()
total = build_index()
print(f"{total} cards in {time.perf_counter() - start:.0f} s")
for card in search("a ship lost in space"):
    print(card["card"].splitlines()[0])
