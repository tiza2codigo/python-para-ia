# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `ranking.py` · `ejercicio_intento`

```python
from models import Movie

movies = [
    Movie("Matrix", 1999, 8.7),
    Movie("Titanic", 1997, 7.9),
    Movie("Coco", 2017, 8.4),
    Movie("Regreso al futuro", 1985, 9.1),
    Movie("El viaje de Chihiro", 2001, 8.7),
    Movie("Up", 2009, 8.0),
]

ranking = sorted(movies, key=lambda m: m.rating, reverse=True)
for m in ranking:
    print(m.rating, m.title)
```
