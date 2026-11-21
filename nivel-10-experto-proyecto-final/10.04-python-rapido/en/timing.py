import time

from cinebot import assistant
from cinebot.assistant import Assistant

QUESTION = ("Hi, I'm Leo. Can you recommend "
            "a movie similar to Teo's Dream?")
times = {}


def timed(step, function):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        times[step] = times.get(step, 0) + time.perf_counter() - start
        return result
    return wrapper


assistant.search = timed("retrieval", assistant.search)
assistant.run_tool = timed("tools", assistant.run_tool)
assistant.ollama.chat = timed("model", assistant.ollama.chat)

for attempt in [1, 2]:
    times.clear()
    start = time.perf_counter()
    Assistant().ask(QUESTION)
    total = time.perf_counter() - start
    times["other"] = total - sum(times.values())
    print(f"Question {attempt}: {total:.2f} s")
    for step, seconds in times.items():
        print(f"  {step:<13}{seconds:6.2f} s {seconds / total:4.0%}")
