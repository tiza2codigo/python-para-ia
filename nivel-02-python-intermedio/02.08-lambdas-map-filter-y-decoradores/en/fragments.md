# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `ranking.py` · `ejercicio_intento`

```python
from models import Movie

movies = [
    Movie("The Matrix", 1999, 8.7),
    Movie("Titanic", 1997, 7.9),
    Movie("Coco", 2017, 8.4),
    Movie("Back to the Future", 1985, 9.1),
    Movie("Spirited Away", 2001, 8.7),
    Movie("Up", 2009, 8.0),
]

ranking = sorted(movies, key=lambda m: m.rating, reverse=True)
for m in ranking:
    print(m.rating, m.title)
```
