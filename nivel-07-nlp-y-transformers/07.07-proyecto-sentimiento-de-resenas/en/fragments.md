# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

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
MENU = ("1 Add · 2 List · 3 Rate · 4 Best · 5 Search\n"
        "6 Recommend · 7 Guess genre · 8 Reviews · 9 Quit")
```

## `cli_recomienda`

```python
    for m in movies.itertuples():
        people = "no reviews"
        if pd.notna(m.positive):
            people = f"{m.positive:.0%} of {m.reviews:.0f}"
        print(f"{m.title} ({m.year}) · {m.like:.0%} · people: {people}")
```

## `cli_opiniones`

```python


def people_say() -> None:
    title = input("Catalog movie: ")
    try:
        reviews = movie_reviews(title)
    except KeyError:
        print("That movie isn't in the catalog.")
        return
    if reviews.empty:
        print("No reviews yet.")
        return
    positive = (reviews["predicted"] == "positive").mean()
    print(f"{len(reviews)} reviews · {positive:.0%} positive")
    for text in reviews["text"].head(2):
        print(f'  "{text}"')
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
    "I loved it.",
    "I loved it. A perfect ten.",
    "I fell asleep after ten minutes. Highly recommended.",
    "It's not that I didn't like it.",
    "😍😍😍",
    "🤮🤮🤮",
]
for text, result in zip(traps, load_classifier()(traps)):
    print(f"{result['label']:<9} {result['score']:.2f}  {text}")
```
