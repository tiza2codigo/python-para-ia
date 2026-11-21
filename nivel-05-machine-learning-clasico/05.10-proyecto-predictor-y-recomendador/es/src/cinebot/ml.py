"""Modelos de CineBot: el predictor de notas y el recomendador."""
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from cinebot.data import DATA, load_catalog

MODELS = DATA.parent / "models"
NUMERIC = ["duration_min", "year", "log_budget"]
CATEGORIES = ["genre", "country", "director"]


def rating_features(movies: pd.DataFrame) -> pd.DataFrame:
    # el logaritmo del presupuesto, antes de la cadena, como en el 5.8
    return movies.assign(log_budget=np.log(movies["budget_musd"]))


def pipeline(numeric: list, categories: list, model) -> Pipeline:
    numbers = Pipeline([
        ("impute", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
    ])
    prep = ColumnTransformer([
        ("num", numbers, numeric),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categories),
    ])
    return Pipeline([("prep", prep), ("model", model)])


def train(model, data: pd.DataFrame, target: str, name: str) -> float:
    scores = cross_val_score(model, data, data[target], cv=5)
    model.fit(data, data[target])
    MODELS.mkdir(exist_ok=True)
    joblib.dump(model, MODELS / f"{name}.joblib")
    return scores.mean()


def train_rating_model() -> float:
    model = pipeline(NUMERIC, CATEGORIES, LinearRegression())
    catalog = rating_features(load_catalog())
    return train(model, catalog, "rating", "rating")


def predict_rating(movie: dict) -> float:
    model = joblib.load(MODELS / "rating.joblib")
    data = rating_features(pd.DataFrame([movie]))
    return float(model.predict(data)[0])


def movie_vectors(catalog: pd.DataFrame) -> np.ndarray:
    numbers = catalog[["rating", "duration_min", "year"]].copy()
    numbers["log_budget"] = np.log(catalog["budget_musd"])
    scaled = StandardScaler().fit_transform(numbers)
    genres = pd.get_dummies(catalog["genre"]).to_numpy(dtype=float)
    return np.hstack([scaled, genres])


def cosine(vectors: np.ndarray, target: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(vectors, axis=1) * np.linalg.norm(target)
    return vectors @ target / norms


def similar_movies(title: str, k: int = 5) -> pd.DataFrame:
    catalog = load_catalog()
    matches = catalog.index[catalog["title"] == title]
    if matches.empty:
        raise KeyError(title)
    i = matches[0]
    vectors = movie_vectors(catalog)
    sims = cosine(vectors, vectors[i])
    order = sims.argsort()[::-1]
    order = order[order != i][:k]  # sin la propia película
    similar = catalog.iloc[order].copy()
    similar["similarity"] = sims[order]
    return similar


def train_like_model() -> float:
    likes = pd.read_csv(DATA / "leo_likes.csv")
    data = likes.merge(load_catalog(), on="movie_id")
    model = pipeline(["rating", "duration_min", "year"], ["genre"],
                     LogisticRegression())
    return train(model, data, "liked", "leo")


def recommend(title: str, k: int = 5) -> pd.DataFrame:
    similar = similar_movies(title, k=20)
    model = joblib.load(MODELS / "leo.joblib")
    similar["like"] = model.predict_proba(similar)[:, 1]
    return similar[similar["like"] >= 0.5].head(k)
