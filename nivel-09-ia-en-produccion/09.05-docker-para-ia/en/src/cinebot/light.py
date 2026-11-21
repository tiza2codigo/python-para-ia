"""CineBot's light mode: answers with the catalog and the recommender, no LLM."""
from cinebot.data import load_catalog
from cinebot.ml import recommend

CATALOG = load_catalog()


def quote(titles) -> str:
    return ", ".join(f'"{title}"' for title in titles)


def answer(question: str) -> str:
    text = question.lower()
    titles = [t for t in CATALOG["title"] if t.lower() in text]
    if titles:
        title = max(titles, key=len)
        if "similar" in text:
            return "You'll like: " + quote(recommend(title, k=3)["title"])
        movie = CATALOG[CATALOG["title"] == title].iloc[0]
        return f'"{title}" ({movie.year}) · {movie.genre} · rating {movie.rating}'
    for genre in CATALOG["genre"].unique():
        if genre.lower() in text:
            best = CATALOG[CATALOG["genre"] == genre].nlargest(3, "rating")
            return f"The best {genre.lower()} movies: " + quote(best["title"])
    return "In light mode I only know titles and genres from the catalog."
