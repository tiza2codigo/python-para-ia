# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `src/cinebot/models.py` · `debate_rojo`

```python
from dataclasses import dataclass


@dataclass
class Movie:
    title: str
    year: int
    rating: float

    def is_classic(self, cutoff: int = 1990) -> bool:
        return self.rating < cutoff

    def rate(self, new_rating: float) -> None:
        if new_rating < 0 or new_rating > 10:
            raise ValueError("Rating must be between 0 and 10")
        self.rating = new_rating
```

## `main.py` · `demo_mypy`

```python
from cinebot.models import Movie

year = input("Release year: ")
movie = Movie("Coco", year, 8.4)
print(movie.is_classic())
```
