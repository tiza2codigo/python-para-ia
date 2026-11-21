from cinebot.ml import recommend
from cinebot.models import Collection, Movie
from cinebot.storage import load, save
from cinebot.vision import predict_poster

MENU = ("1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar"
        " · 6 Recomendar · 7 Adivinar género · 8 Salir")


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


def recommend_movies() -> None:
    title = input("Película del catálogo: ")
    try:
        movies = recommend(title)
    except KeyError:
        print("No está en el catálogo.")
        return
    if movies.empty:
        print("Ninguna parecida te va a gustar.")
    for m in movies.itertuples():
        print(f"{m.title} ({m.year}) · {m.genre} · {m.like:.0%}")


def guess_genre() -> None:
    path = input("Ruta del cartel: ")
    try:
        genre, prob = predict_poster(path)
    except FileNotFoundError:
        print("No encuentro ese archivo.")
        return
    print(f"Parece {genre}, con un {prob:.0%}")


def main() -> None:
    collection = load()
    print(collection)
    while True:
        print(MENU)
        option = ask_int("Opción: ", 1, 8)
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
        elif option == 6:
            recommend_movies()
        elif option == 7:
            guess_genre()
        else:
            print("¡Hasta pronto!")
            break
