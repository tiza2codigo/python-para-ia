# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `cli_cabeza`

```python
from cinebot.ml import recommend
from cinebot.models import Collection, Movie
from cinebot.storage import load, save

MENU = ("1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar"
        " · 6 Recomendar · 7 Salir")
```

## `cli_rec`

```python


def recommend_movies() -> None:
    title = input("Película del catálogo: ")
    try:
        movies = recommend(title)
    except KeyError:
        print("No está en el catálogo.")
        return
    if movies.empty:
        print("Ninguna parecida te va a gustar.")
    for m in movies.itertuples():
        print(f"{m.title} ({m.year}) · {m.genre} · {m.like:.0%}")
```

## `src/cinebot/ml.py` · `ml_v1`

```python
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
CATEGORIES = ["genre", "country"]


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
```

## `similar.py` · `similar_v1`

```python
from cinebot.ml import similar_movies

similar = similar_movies("La sombra fría")
print(similar[["title", "genre", "year", "similarity"]].round(3))
```
