from cinebot.assistant import Assistant
from cinebot.tools import run_tool

QUESTION = "What do people think of The Lighthouse of the Desert?"
print(run_tool("movie_card", {"title": "The Lighthouse of the Desert"}))
for helped in [False, True]:
    bot = Assistant()
    if not helped:
        bot.known = lambda question: []  # without the program's help
    reply = bot.ask(QUESTION)
    print(f"known={helped} · {bot.calls} → {reply}")
