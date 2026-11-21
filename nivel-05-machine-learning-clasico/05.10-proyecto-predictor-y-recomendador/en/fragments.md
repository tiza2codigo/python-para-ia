# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `cli_cabeza`

```python
from cinebot.ml import recommend
from cinebot.models import Collection, Movie
from cinebot.storage import load, save

MENU = ("1 Add · 2 List · 3 Rate · 4 Best · 5 Search"
        " · 6 Recommend · 7 Quit")
```

## `cli_rec`

```python


def recommend_movies() -> None:
    title = input("Catalog movie: ")
    try:
        movies = recommend(title)
    except KeyError:
        print("That movie isn't in the catalog.")
        return
    if movies.empty:
        print("You won't like any of the similar ones.")
    for m in movies.itertuples():
        print(f"{m.title} ({m.year}) · {m.genre} · {m.like:.0%}")
```

## `src/cinebot/ml.py` · `ml_v1`

```python
"""CineBot's models: the rating predictor and the recommender."""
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
CATEGORIES = ["genre", "country"]


def rating_features(movies: pd.DataFrame) -> pd.DataFrame:
    # the log of the budget, before the pipeline, as in 5.8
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
```

## `similar.py` · `similar_v1`

```python
from cinebot.ml import similar_movies

similar = similar_movies("The Cold Shadow")
print(similar[["title", "genre", "year", "similarity"]].round(3))
```
