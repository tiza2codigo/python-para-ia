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
        breakpoint()
        sims = cosine(self.vectors, self.vectors[movie_id])
        order = sims.argsort()[::-1]
        found = self.catalog.iloc[order[order != movie_id]]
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
