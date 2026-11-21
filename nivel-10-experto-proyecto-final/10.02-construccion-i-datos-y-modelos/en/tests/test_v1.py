"""CineBot version 1 tests: one per user story."""
import pytest

from cinebot.card import movie_card
from cinebot.vision import GENRES

MOVIE = 1867  # The Lighthouse of the Desert
NO_REVIEWS = 5  # a comedy with no reviews


def test_movie_card_is_complete():
    card = movie_card(MOVIE)
    assert card["title"] == "The Lighthouse of the Desert"
    assert 0 <= card["predicted_rating"] <= 10
    assert card["poster_genre"] in GENRES.values()
    assert "positive" in card["reviews"]
    with pytest.raises(KeyError):
        movie_card(99999)


def test_similar_respect_min_rating():
    card = movie_card(MOVIE, min_rating=7)
    similar = card["similar"]
    assert len(similar) == 5
    assert card["title"] not in [m["title"] for m in similar]
    assert all(m["rating"] >= 7 for m in similar)
    genres = [m["genre"] for m in similar]
    assert genres.count(card["genre"]) >= 3, genres


def test_reviews_give_positive_share():
    reviews = movie_card(MOVIE)["reviews"]
    assert reviews["count"] == 7
    assert 0 <= reviews["positive"] <= 1
    assert movie_card(NO_REVIEWS)["reviews"]["positive"] is None


@pytest.mark.skip(reason="story 4: chat")
def test_chat_uses_catalog_titles(): ...


@pytest.mark.skip(reason="story 5: public site")
def test_public_site_is_fast(): ...
