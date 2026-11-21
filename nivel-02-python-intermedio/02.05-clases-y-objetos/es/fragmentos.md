# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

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
matrix = Movie("Matrix", 1999, 8.7)
coco = Movie("Coco", 2017, 8.4)

print(alien.describe())
print(coco.title, coco.year)
print(alien.is_classic())
print(matrix.is_classic())
print(matrix.is_classic(cutoff=2000))
print(coco)
```
