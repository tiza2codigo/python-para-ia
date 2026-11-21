from cinebot.models import Collection, Movie
from cinebot.storage import load, save

MENU = "1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar · 6 Salir"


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
        option = ask_int("Opción: ", 1, 6)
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
        elif option == 5:
            show(collection.search(input("Buscar: ")))
        else:
            print("¡Hasta pronto!")
            break
