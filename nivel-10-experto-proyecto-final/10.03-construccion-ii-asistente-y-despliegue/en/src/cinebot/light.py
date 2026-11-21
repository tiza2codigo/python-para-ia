"""CineBot's light mode: answers with the catalog and the recommender, no LLM."""
from cinebot.data import load_catalog
from cinebot.ml import recommend
from cinebot.stats import count_genre

CATALOG = load_catalog()


def quote(titles) -> str:
    return ", ".join(f'"{title}"' for title in titles)


def find_title(question: str) -> str | None:
    text = question.lower()
    titles = [t for t in CATALOG["title"] if t.lower() in text]
    return max(titles, key=len) if titles else None


def find_genre(question: str) -> str | None:
    text = question.lower()
    genres = CATALOG["genre"].unique()
    return next((g for g in genres if g.lower() in text), None)


def answer(question: str) -> str:
    title, genre = find_title(question), find_genre(question)
    if title:
        if "similar" in question.lower():
            return "You'll like: " + quote(recommend(title, k=3)["title"])
        movie = CATALOG[CATALOG["title"] == title].iloc[0]
        return f'"{title}" ({movie.year}) · {movie.genre} · rating {movie.rating}'
    if genre:
        count_genre(genre)
        best = CATALOG[CATALOG["genre"] == genre].nlargest(3, "rating")
        return f"The best {genre.lower()} movies: " + quote(best["title"])
    return "I only know titles and genres. Try: the best horror movies."
