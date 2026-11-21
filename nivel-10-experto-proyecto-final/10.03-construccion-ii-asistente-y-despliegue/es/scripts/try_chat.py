import sys
from time import perf_counter

from cinebot.assistant import Assistant

bot = Assistant()
for question in sys.argv[1:]:
    start = perf_counter()
    reply = bot.ask(question)
    print(f"Tú: {question}")
    for call in bot.calls:
        print(f"   herramienta: {call}")
    print(f"CineBot: {reply}")
    print(f"   ({perf_counter() - start:.1f} s)")
