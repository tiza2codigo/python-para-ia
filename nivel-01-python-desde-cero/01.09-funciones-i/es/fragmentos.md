# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `ratings.py` · `demo_arreglo`

```python
def average_rating(ratings):
    if len(ratings) == 0:
        return 0.0
    return sum(ratings) / len(ratings)

future = [9, 8, 10, 7]   # Regreso al futuro
orbit = [6, 7, 5]        # Órbita silenciosa
print(average_rating(future))
print(average_rating(orbit))
print(average_rating([]))
```
