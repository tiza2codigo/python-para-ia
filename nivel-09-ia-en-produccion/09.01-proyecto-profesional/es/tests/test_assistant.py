from cinebot import assistant
from cinebot.assistant import Assistant, answer


def test_trim(monkeypatch):
    bot = Assistant(max_messages=4)
    monkeypatch.setattr(bot, "chat", lambda messages: "Vale.")
    for question in ["uno", "dos", "tres"]:
        bot.ask(question)
    contents = [m["content"] for m in bot.messages]
    assert contents == ["dos", "Vale.", "tres", "Vale."]


def first_question(messages):
    return messages[1]["content"]


def test_answer_remembers(monkeypatch):
    monkeypatch.setattr(assistant, "search", lambda question: [])
    monkeypatch.setattr(assistant.BOT, "chat", first_question)
    assert answer("Hola, soy Marta.") == "Hola, soy Marta."
    assert "Marta" in answer("¿Cómo me llamo?")
