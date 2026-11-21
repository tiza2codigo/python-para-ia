# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `watchlist.py` · `demo_codigo`

```python
# Mis películas pendientes
movies = ["Matrix", "Coco", "Titanic"]
movies.append("Regreso al futuro")
movies.append("Alien")
movies.remove("Coco")  # ya la he visto
movies.sort()
print("Pendientes:", len(movies))
for title in movies:
    print(title)
```
