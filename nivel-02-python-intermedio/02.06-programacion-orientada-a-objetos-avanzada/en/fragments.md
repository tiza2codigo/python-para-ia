# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `movie.py` · `gancho`

```python
class Movie:
    def __init__(self, title, year, rating):
        self.title = title
        self.year = year
        self.rating = rating

    def __str__(self):
        return f"{self.title} ({self.year}) · {self.rating}"

    def __eq__(self, other):
        return self.title == other.title and self.year == other.year


matrix = Movie("The Matrix", 1999, 8.7)
twin = Movie("The Matrix", 1999, 8.7)
print(matrix)
print(matrix == twin)
```

## `movie.py` · `str_eq`

```python
class Movie:
    def __init__(self, title, year, rating):
        self.title = title
        self.year = year
        self.rating = rating

    def __str__(self):
        return f"{self.title} ({self.year}) · {self.rating}"

    def __eq__(self, other):
        return self.title == other.title and self.year == other.year
```

## `main.py` · `demo_prueba`

```python
from models import Movie

matrix = Movie("The Matrix", 1999, 8.7)
twin = Movie("The Matrix", 1999, 8.7)
print(matrix)
print(matrix == twin)
print(matrix.is_classic())
```
