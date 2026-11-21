# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `movie.py` · `demo_print`

```python
class Movie:
    def __init__(self, title, year, rating):
        self.title = title
        self.year = year
        self.rating = rating

    def describe(self):
        return f"{self.title} ({self.year}) · {self.rating}"

    def is_classic(self, cutoff=1990):
        return self.year < cutoff


alien = Movie("Alien", 1979, 8.5)
matrix = Movie("The Matrix", 1999, 8.7)
coco = Movie("Coco", 2017, 8.4)

print(alien.describe())
print(coco.title, coco.year)
print(alien.is_classic())
print(matrix.is_classic())
print(matrix.is_classic(cutoff=2000))
print(coco)
```
