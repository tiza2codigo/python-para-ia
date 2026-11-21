# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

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


matrix = Movie("Matrix", 1999, 8.7)
twin = Movie("Matrix", 1999, 8.7)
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

matrix = Movie("Matrix", 1999, 8.7)
twin = Movie("Matrix", 1999, 8.7)
print(matrix)
print(matrix == twin)
print(matrix.is_classic())
```
