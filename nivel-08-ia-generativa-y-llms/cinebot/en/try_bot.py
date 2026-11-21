from cinebot.assistant import Assistant

bot = Assistant(max_messages=4)
for question in ["Hi, I'm Leo.", "Could you recommend a comedy?",
                 "And a horror one?"]:
    bot.ask(question)
    asked = [m["content"] for m in bot.messages if m["role"] == "user"]
    print(len(bot.messages), "messages:", asked)
