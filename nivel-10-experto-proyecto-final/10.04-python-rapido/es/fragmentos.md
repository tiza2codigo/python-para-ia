# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `ml_sentiment`

```python
@cache
def movie_sentiment() -> pd.DataFrame:
```

## `tools_cache`

```python
from functools import lru_cache


@lru_cache(maxsize=256)
def get_movie(title: str) -> str:
```

## `tools_doc`

```python
"""Herramientas de CineBot: el modelo las pide y el programa las ejecuta."""
```
