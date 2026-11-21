# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `prueba_reto`

```python
import httpx

params = {"genre": "Comedia", "min_rating": 8.5}
movies = httpx.get("http://localhost:8000/movies", params=params).json()
print(movies[0])
for movie in movies:
    print(movie["title"], movie["year"], movie["rating"])
```
