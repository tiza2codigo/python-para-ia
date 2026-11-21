"""CineBot's tools: the model asks for them and the program runs them."""
from cinebot import card
from cinebot.data import load_catalog
from cinebot.services import get_services


def lines(movies) -> str:
    rows = [f'"{m.title}" ({m.year}) · rating {m.rating}' for m in movies.itertuples()]
    return "\n".join(rows)


def movie_card(title: str) -> str:
    """Gives the card of one specific movie: what people think,
    whether Leo will like it, and five similar movies.

    Args:
        title: the exact title of a movie in the catalog
    """
    catalog = get_services().catalog
    ids = catalog.index[catalog["title"] == title]
    if ids.empty:
        return f"{title} isn't in the catalog."
    c = card.movie_card(ids[0])
    reviews = c["reviews"]
    opinion = (f"{reviews['count']} reviews, {reviews['positive']:.0%} positive"
               if reviews["count"] else "no reviews")
    similar = ", ".join(f'"{m["title"]}"' for m in c["similar"])
    return "\n".join([
        f'"{c["title"]}" ({c["year"]}) · {c["genre"]} · rating {c["rating"]}',
        f"Predicted rating: {c['predicted_rating']} · Leo will like it: {c['leo_likes']:.0%}",
        f"What people think: {opinion}",
        f"Similar: {similar}",
        f"Why: {c['explanation']}",
    ])


def search_catalog(genre: str, min_rating: float) -> str:
    """Finds the best movies of a genre, like Comedy or Horror.

    Args:
        genre: the genre, like Comedy, Horror or Sci-Fi
        min_rating: the minimum rating, from 0 to 10
    """
    catalog = load_catalog()
    same = catalog["genre"].str.lower() == genre.lower()
    found = catalog[same & (catalog["rating"] >= float(min_rating))]
    best = found.nlargest(3, "rating")
    if best.empty:
        return "There are none."
    return f"The best {genre} movies rated {min_rating} or more:\n" + lines(best)


TOOLS = {f.__name__: f for f in [movie_card, search_catalog]}


def run_tool(name: str, args: dict) -> str:
    try:
        return TOOLS[name](**args)
    except (KeyError, TypeError, ValueError) as error:
        return f"Error: {error!r}"
