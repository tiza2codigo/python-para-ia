import time

from cinebot import assistant
from cinebot.assistant import Assistant

QUESTION = ("Hola, soy Leo. ¿Me recomiendas alguna "
            "película parecida a El sueño de Teo?")
times = {}


def timed(step, function):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        times[step] = times.get(step, 0) + time.perf_counter() - start
        return result
    return wrapper


assistant.search = timed("recuperación", assistant.search)
assistant.run_tool = timed("herramientas", assistant.run_tool)
assistant.ollama.chat = timed("modelo", assistant.ollama.chat)

for attempt in [1, 2]:
    times.clear()
    start = time.perf_counter()
    Assistant().ask(QUESTION)
    total = time.perf_counter() - start
    times["resto"] = total - sum(times.values())
    print(f"Pregunta {attempt}: {total:.2f} s")
    for step, seconds in times.items():
        print(f"  {step:<13}{seconds:6.2f} s {seconds / total:4.0%}")
