from cinebot.assistant import Assistant
from cinebot.tools import run_tool

QUESTION = "¿Qué opina la gente de El faro del desierto?"
print(run_tool("movie_card", {"title": "El faro del desierto"}))
for helped in [False, True]:
    bot = Assistant()
    if not helped:
        bot.known = lambda question: []  # sin la ayuda del programa
    reply = bot.ask(QUESTION)
    print(f"known={helped} · {bot.calls} → {reply}")
