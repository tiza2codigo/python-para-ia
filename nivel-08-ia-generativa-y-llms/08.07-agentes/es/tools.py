import json
import pandas as pd

movies = pd.read_csv("data/movies.csv")
reviews = pd.read_csv("data/review_texts.csv")

def search_catalog(genre: str, min_rating: float) -> str:
    """Busca películas de un género, como Drama o Ciencia ficción,
    con una nota mínima."""
    same = movies["genre"].str.lower() == genre.lower()
    found = movies[same & (movies["rating"] >= min_rating)]
    top = found.nlargest(3, "rating")[["movie_id", "title"]]
    return top.to_json(orient="records", force_ascii=False)

def get_reviews_summary(movie_id: int) -> str:
    """Cuenta las reseñas de una película y el porcentaje de positivas."""
    mine = reviews[reviews["movie_id"] == movie_id]
    positive = round((mine["sentiment"] == "positive").mean() * 100)
    return json.dumps({"movie_id": movie_id, "reviews": len(mine),
                       "positive_pct": positive})

def compare_movies(ids: list[int]) -> str:
    """Compara varias películas por año, nota y votos."""
    rows = movies[movies["movie_id"].isin(ids)]
    columns = ["title", "year", "rating", "votes"]
    return rows[columns].to_json(orient="records", force_ascii=False)

TOOLS = {"search_catalog": search_catalog,
         "get_reviews_summary": get_reviews_summary,
         "compare_movies": compare_movies}
