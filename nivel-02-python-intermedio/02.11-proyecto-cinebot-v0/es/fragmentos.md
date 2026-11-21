# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `src/cinebot/models.py` (desde la línea 25) · `error_lista`

```python
    movies: list[Movie] = []
```

## `st_load_v1`

```python
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return collection
    for item in data:
```

## `st_load`

```python
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return collection
    for item in json.loads(text):
```

## `test_movie`

```python
import pytest

from cinebot.models import Movie


def test_old_movie_is_classic():
    alien = Movie("Alien", 1979, 8.5)
    assert alien.is_classic()


def test_recent_movie_is_not_classic():
    coco = Movie("Coco", 2017, 8.4)
    assert not coco.is_classic()


def test_rate_changes_rating():
    coco = Movie("Coco", 2017, 8.4)
    coco.rate(9.1)
    assert coco.rating == 9.1


def test_rate_rejects_eleven():
    coco = Movie("Coco", 2017, 8.4)
    with pytest.raises(ValueError):
        coco.rate(11)
    assert coco.rating == 8.4
```

## `demo_storage`

```python
from cinebot.models import Movie
from cinebot.storage import load, save

collection = load()
print("Al empezar:", len(collection))
collection.add(Movie("Coco", 2017, 8.4))
save(collection)
print("Al terminar:", len(collection))
```

## `src/cinebot/storage.py` · `storage`

```python
import json
from dataclasses import asdict
from pathlib import Path

from cinebot.models import Collection, Movie

DATA_FILE = Path("movies.json")


def load(path: Path = DATA_FILE) -> Collection:
    collection = Collection("Mi colección")
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return collection
    for item in json.loads(text):
        collection.add(Movie(**item))
    return collection


def save(collection: Collection, path: Path = DATA_FILE) -> None:
    data = [asdict(movie) for movie in collection]
    text = json.dumps(data, indent=2, ensure_ascii=False)
    path.write_text(text, encoding="utf-8")
```

## `src/cinebot/cli.py` · `cli`

```python
from cinebot.models import Collection, Movie
from cinebot.storage import load, save

MENU = "1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Salir"


def ask_int(prompt: str, low: int, high: int) -> int:
    if low > high:
        raise ValueError("low no puede ser mayor que high")
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Escribe un número entero.")
        else:
            if low <= number <= high:
                return number
            print(f"Tiene que estar entre {low} y {high}.")


def show(movies) -> None:
    for number, movie in enumerate(movies, start=1):
        print(f"{number}. {movie}")


def add_movie(collection: Collection) -> None:
    title = input("Título: ")
    year = ask_int("Año: ", 1888, 2030)
    rating = ask_int("Nota (0-10): ", 0, 10)
    collection.add(Movie(title, year, rating))
    print(f"Añadida: {title}")


def rate_movie(collection: Collection) -> None:
    if not collection:
        print("La colección está vacía.")
        return
    show(collection)
    number = ask_int("¿Cuál? ", 1, len(collection))
    movie = collection.movies[number - 1]
    movie.rate(ask_int("Nueva nota (0-10): ", 0, 10))
    print(f"{movie.title}: {movie.rating}")


def main() -> None:
    collection = load()
    print(collection)
    while True:
        print(MENU)
        option = ask_int("Opción: ", 1, 5)
        if option == 1:
            add_movie(collection)
            save(collection)
        elif option == 2:
            show(collection)
        elif option == 3:
            rate_movie(collection)
            save(collection)
        elif option == 4:
            show(collection.best(3))
        else:
            print("¡Hasta pronto!")
            break
```

## `movies.json` · `json`

```json
[
  {
    "title": "Regreso al futuro",
    "year": 1985,
    "rating": 9
  },
  {
    "title": "Coco",
    "year": 2017,
    "rating": 10
  },
  {
    "title": "Matrix",
    "year": 1999,
    "rating": 9
  }
]
```
