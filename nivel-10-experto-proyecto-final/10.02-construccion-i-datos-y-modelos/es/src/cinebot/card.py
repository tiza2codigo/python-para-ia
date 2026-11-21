"""La ficha completa de una película: todos los modelos de CineBot juntos."""
from cinebot.services import get_services

SIMILAR = ["title", "genre", "rating"]


def movie_card(movie_id: int, min_rating: float = 0) -> dict:
    s = get_services()
    row = s.catalog.loc[[movie_id]]
    movie = row.iloc[0]
    return {
        "title": movie["title"],
        "year": int(movie["year"]),
        "genre": movie["genre"],
        "rating": float(movie["rating"]),
        "predicted_rating": round(float(s.rating_model.predict(row)[0]), 1),
        "leo_likes": round(float(s.like_model.predict_proba(row)[0, 1]), 2),
        "poster_genre": s.poster_genre(movie_id),
        "reviews": s.opinion(movie_id),
        "similar": s.similar(movie_id, min_rating)[SIMILAR].to_dict("records"),
    }
