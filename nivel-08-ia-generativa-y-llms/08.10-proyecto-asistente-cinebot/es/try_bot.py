from cinebot.assistant import Assistant

bot = Assistant()
for question in ["Recomiéndame ciencia ficción con buenas críticas.",
                 "¿Qué opina la gente de El códice en la niebla?"]:
    reply = bot.ask(question)
    print("Herramientas:", bot.calls)
    print("CineBot:", reply)
