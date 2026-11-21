from cinebot.assistant import Assistant

bot = Assistant()
for question in ["Recommend me some well-reviewed sci-fi.",
                 "What do people think of The Codex in the Fog?"]:
    reply = bot.ask(question)
    print("Tools:", bot.calls)
    print("CineBot:", reply)
