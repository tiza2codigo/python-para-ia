from datetime import date

from cinebot.stats import count_genre


def test_counts_per_day():
    day = date(2026, 1, 1)
    count_genre("Horror", day)
    counts = count_genre("horror", day)
    assert counts["horror"] == 2


def test_new_day_starts_at_zero():
    counts = count_genre("Horror", date(2026, 1, 2))
    assert counts["horror"] == 1
