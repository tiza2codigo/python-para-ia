from cinebot import assistant
from cinebot.assistant import Assistant, answer


def test_trim(monkeypatch):
    bot = Assistant(max_messages=4)
    monkeypatch.setattr(bot, "chat", lambda messages: "Okay.")
    for question in ["one", "two", "three"]:
        bot.ask(question)
    contents = [m["content"] for m in bot.messages]
    assert contents == ["two", "Okay.", "three", "Okay."]


def first_question(messages):
    return messages[1]["content"]


def test_answer_remembers(monkeypatch):
    monkeypatch.setattr(assistant, "search", lambda question: [])
    monkeypatch.setattr(assistant.BOT, "chat", first_question)
    assert answer("Hi, I'm Marta.") == "Hi, I'm Marta."
    assert "Marta" in answer("What's my name?")
