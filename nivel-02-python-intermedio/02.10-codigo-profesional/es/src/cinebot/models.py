from dataclasses import dataclass


@dataclass
class Movie:
    title: str
    year: int
    rating: float

    def is_classic(self, cutoff: int = 1990) -> bool:
        return self.year < cutoff

    def rate(self, new_rating: float) -> None:
        if new_rating < 0 or new_rating > 10:
            raise ValueError("La nota debe estar entre 0 y 10")
        self.rating = new_rating


class Collection:
    def __init__(self, name: str) -> None:
        self.name = name
        self.movies: list[Movie] = []

    def add(self, movie: Movie) -> None:
        self.movies.append(movie)

    def __len__(self) -> int:
        return len(self.movies)

    def best(self, n: int) -> list[Movie]:
        return sorted(self.movies, key=lambda m: m.rating, reverse=True)[:n]
