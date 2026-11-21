from dataclasses import dataclass


@dataclass
class Movie:
    title: str
    year: int
    rating: float

    def is_classic(self, cutoff=1990):
        return self.year < cutoff


class Collection:
    def __init__(self, name):
        self.name = name
        self.movies = []

    def add(self, movie):
        self.movies.append(movie)

    def __len__(self):
        return len(self.movies)

    def __str__(self):
        return f"{self.name}: {len(self)} películas"

    def __iter__(self):
        return iter(self.movies)

    def best(self, n):
        return sorted(self.movies, key=lambda m: m.rating, reverse=True)[:n]

    def __contains__(self, title):
        return any(m.title == title for m in self.movies)


class Series(Movie):
    def __init__(self, title, year, rating, seasons):
        super().__init__(title, year, rating)
        self.seasons = seasons
