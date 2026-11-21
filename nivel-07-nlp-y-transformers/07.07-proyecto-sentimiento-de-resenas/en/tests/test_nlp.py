from cinebot.nlp import review_sentiment


def test_clear_positive():
    text = "I loved the soundtrack. Highly recommended."
    assert review_sentiment(text) == "positive"


def test_clear_negative():
    text = "The script is a mess. A waste of time."
    assert review_sentiment(text) == "negative"
