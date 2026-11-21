"""CineBot's tools: the model asks for them and the program runs them."""
from functools import lru_cache

from cinebot.data import load_catalog
from cinebot.ml import movie_reviews, recommend
from cinebot.rag import cards


def lines(movies) -> str:
    rows = [f"{m.title} ({m.year}) · rating {m.rating}" for m in movies.itertuples()]
    return "\n".join(rows)


@lru_cache(maxsize=256)
def get_movie(title: str) -> str:
    """Gives the card of a movie in the catalog: year, genre, rating and synopsis.

    Args:
        title: the exact title of a movie in the catalog
    """
    found = cards().get(where={"title": title})["documents"]
    return found[0] if found else f"{title} isn't in the catalog."


def search_catalog(genre: str, min_rating: float) -> str:
    """Finds the best movies in the catalog for a genre.

    Args:
        genre: the genre, like Comedy, Horror or Sci-Fi
        min_rating: the minimum rating, from 0 to 10
    """
    catalog = load_catalog()
    same = catalog["genre"].str.lower() == genre.lower()
    found = catalog[same & (catalog["rating"] >= float(min_rating))]
    return lines(found.nlargest(3, "rating")) or "There are none."


def similar_to(title: str) -> str:
    """Recommends movies similar to one in the catalog that Leo will like.

    Args:
        title: the exact title of a movie in the catalog
    """
    try:
        movies = recommend(title, k=3)
    except KeyError:
        return f"{title} isn't in the catalog."
    return lines(movies) or "He won't like any similar ones."


def reviews_summary(title: str) -> str:
    """Sums up what people think of a movie in the catalog.

    Args:
        title: the exact title of a movie in the catalog
    """
    try:
        reviews = movie_reviews(title)
    except KeyError:
        return f"{title} isn't in the catalog."
    if reviews.empty:
        return f"{title} has no reviews yet."
    positive = (reviews["predicted"] == "positive").mean()
    return f"{title}: {len(reviews)} reviews, {positive:.0%} positive"


TOOLS = {f.__name__: f for f in [get_movie, search_catalog,
                                 similar_to, reviews_summary]}


def run_tool(name: str, args: dict) -> str:
    try:
        return TOOLS[name](**args)
    except (KeyError, TypeError, ValueError) as error:
        return f"Error: {error!r}"
