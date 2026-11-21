# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `tests/test_v1.py` · `tests_skip`

```python
"""Tests de la versión 1 de CineBot: uno por historia de usuario."""
import pytest


@pytest.mark.skip(reason="historia 1: ficha")
def test_movie_card_is_complete(): ...


@pytest.mark.skip(reason="historia 2: parecidas")
def test_similar_respect_min_rating(): ...


@pytest.mark.skip(reason="historia 3: opinión")
def test_reviews_give_positive_share(): ...


@pytest.mark.skip(reason="historia 4: chat")
def test_chat_uses_catalog_titles(): ...


@pytest.mark.skip(reason="historia 5: web pública")
def test_public_site_is_fast(): ...
```

## `tests/test_v1.py` · `tests_1`

```python
"""Tests de la versión 1 de CineBot: uno por historia de usuario."""
import pytest

from cinebot.card import movie_card
from cinebot.vision import GENRES

MOVIE = 1867  # El faro del desierto
NO_REVIEWS = 5  # una comedia sin reseñas


def test_movie_card_is_complete():
    card = movie_card(MOVIE)
    assert card["title"] == "El faro del desierto"
    assert 0 <= card["predicted_rating"] <= 10
    assert card["poster_genre"] in GENRES.values()
    assert "positive" in card["reviews"]
    with pytest.raises(KeyError):
        movie_card(99999)


@pytest.mark.skip(reason="historia 2: parecidas")
def test_similar_respect_min_rating(): ...


@pytest.mark.skip(reason="historia 3: opinión")
def test_reviews_give_positive_share(): ...


@pytest.mark.skip(reason="historia 4: chat")
def test_chat_uses_catalog_titles(): ...


@pytest.mark.skip(reason="historia 5: web pública")
def test_public_site_is_fast(): ...
```

## `tests/test_v1.py` · `tests_12`

```python
"""Tests de la versión 1 de CineBot: uno por historia de usuario."""
import pytest

from cinebot.card import movie_card
from cinebot.vision import GENRES

MOVIE = 1867  # El faro del desierto
NO_REVIEWS = 5  # una comedia sin reseñas


def test_movie_card_is_complete():
    card = movie_card(MOVIE)
    assert card["title"] == "El faro del desierto"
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


@pytest.mark.skip(reason="historia 3: opinión")
def test_reviews_give_positive_share(): ...


@pytest.mark.skip(reason="historia 4: chat")
def test_chat_uses_catalog_titles(): ...


@pytest.mark.skip(reason="historia 5: web pública")
def test_public_site_is_fast(): ...
```

## `src/cinebot/services.py` · `services`

```python
"""Servicios de CineBot: los datos y los modelos, cargados una sola vez."""
from functools import cache

import joblib
import pandas as pd

from cinebot.config import settings
from cinebot.data import load_catalog
from cinebot.ml import cosine, movie_vectors
from cinebot.nlp import load_classifier
from cinebot.vision import load_model, predict_poster


class Services:
    def __init__(self):
        data, models = settings.data_dir, settings.models_dir
        self.catalog = load_catalog().set_index("movie_id", drop=False)
        self.reviews = pd.read_csv(data / "review_texts.csv")
        self.vectors = movie_vectors(self.catalog)
        self.rating_model = joblib.load(models / "rating.joblib")
        self.like_model = joblib.load(models / "leo.joblib")
        self.sentiment = load_classifier()
        self.poster_model = load_model()
        self.posters = data / "posters" / "movies"

    def similar(self, movie_id: int, min_rating: float = 0) -> pd.DataFrame:
        i = self.catalog.index.get_loc(movie_id)
        sims = cosine(self.vectors, self.vectors[i])
        order = sims.argsort()[::-1]
        found = self.catalog.iloc[order[order != i]]
        return found[found["rating"] >= min_rating].head(5)

    def poster_genre(self, movie_id: int) -> str | None:
        path = self.posters / f"{movie_id}.png"
        if not path.exists():
            return None
        return predict_poster(path)[0]

    def opinion(self, movie_id: int) -> dict:
        texts = self.reviews.loc[self.reviews["movie_id"] == movie_id, "text"]
        if texts.empty:
            return {"count": 0, "positive": None}
        labels = [r["label"] for r in self.sentiment(texts.tolist())]
        positive = labels.count("positive") / len(labels)
        return {"count": len(labels), "positive": round(positive, 2)}


@cache
def get_services() -> Services:
    return Services()
```
