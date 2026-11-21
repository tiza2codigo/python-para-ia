# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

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
            raise ValueError("La nota debe estar entre 0 y 10")
        self.rating = new_rating
```

## `main.py` · `demo_mypy`

```python
from cinebot.models import Movie

year = input("Año de estreno: ")
movie = Movie("Coco", year, 8.4)
print(movie.is_classic())
```
