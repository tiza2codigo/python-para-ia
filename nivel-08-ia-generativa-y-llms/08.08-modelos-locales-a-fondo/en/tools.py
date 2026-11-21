import json
import pandas as pd

movies = pd.read_csv("data/movies.csv")
reviews = pd.read_csv("data/review_texts.csv")

def search_catalog(genre: str, min_rating: float) -> str:
    """Finds movies in a genre, such as Drama or Sci-Fi,
    with a minimum rating."""
    same = movies["genre"].str.lower() == genre.lower()
    found = movies[same & (movies["rating"] >= min_rating)]
    top = found.nlargest(3, "rating")[["movie_id", "title"]]
    return top.to_json(orient="records", force_ascii=False)

def get_reviews_summary(movie_id: int) -> str:
    """Counts a movie's reviews and the percentage that are positive."""
    mine = reviews[reviews["movie_id"] == movie_id]
    positive = round((mine["sentiment"] == "positive").mean() * 100)
    return json.dumps({"movie_id": movie_id, "reviews": len(mine),
                       "positive_pct": positive})

def compare_movies(ids: list[int]) -> str:
    """Compares several movies by year, rating and votes."""
    rows = movies[movies["movie_id"].isin(ids)]
    columns = ["title", "year", "rating", "votes"]
    return rows[columns].to_json(orient="records", force_ascii=False)

TOOLS = {"search_catalog": search_catalog,
         "get_reviews_summary": get_reviews_summary,
         "compare_movies": compare_movies}
