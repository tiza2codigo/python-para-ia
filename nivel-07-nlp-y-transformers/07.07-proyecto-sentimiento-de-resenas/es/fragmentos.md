# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `ml_recomienda`

```python


def recommend(title: str, k: int = 5) -> pd.DataFrame:
    similar = similar_movies(title, k=20)
    model = joblib.load(MODELS / "leo.joblib")
    similar["like"] = model.predict_proba(similar)[:, 1]
    liked = similar[similar["like"] >= 0.5]
    liked = liked.join(movie_sentiment(), on="movie_id")
    return liked.sort_values("positive", ascending=False).head(k)
```

## `ml_resenas`

```python


def movie_reviews(title: str) -> pd.DataFrame:
    catalog = load_catalog()
    ids = catalog.loc[catalog["title"] == title, "movie_id"]
    if ids.empty:
        raise KeyError(title)
    reviews = pd.read_csv(DATA / "review_sentiment.csv")
    return reviews[reviews["movie_id"] == ids.iloc[0]]
```

## `cli_menu`

```python
MENU = ("1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar\n"
        "6 Recomendar · 7 Adivinar género · 8 Opiniones · 9 Salir")
```

## `cli_recomienda`

```python
    for m in movies.itertuples():
        people = "sin reseñas"
        if pd.notna(m.positive):
            people = f"{m.positive:.0%} de {m.reviews:.0f}"
        print(f"{m.title} ({m.year}) · {m.like:.0%} · gente: {people}")
```

## `cli_opiniones`

```python


def people_say() -> None:
    title = input("Película del catálogo: ")
    try:
        reviews = movie_reviews(title)
    except KeyError:
        print("No está en el catálogo.")
        return
    if reviews.empty:
        print("Todavía no tiene reseñas.")
        return
    positive = (reviews["predicted"] == "positive").mean()
    print(f"{len(reviews)} reseñas · {positive:.0%} positivas")
    for text in reviews["text"].head(2):
        print(f"  «{text}»")
```

## `cli_main`

```python
        elif option == 7:
            guess_genre()
        elif option == 8:
            people_say()
        else:
```

## `trampas`

```python
from cinebot.nlp import load_classifier

traps = [
    "Me encantó.",
    "Me encantó. Un diez.",
    "Me dormí a los diez minutos. Imprescindible.",
    "No es que no me gustara.",
    "😍😍😍",
    "🤮🤮🤮",
]
for text, result in zip(traps, load_classifier()(traps)):
    print(f"{result['label']:<9} {result['score']:.2f}  {text}")
```
