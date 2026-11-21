from cinebot.models import Collection, Movie
from cinebot.storage import load, save

MENU = "1 Add · 2 List · 3 Rate · 4 Best · 5 Search · 6 Quit"


def ask_int(prompt: str, low: int, high: int) -> int:
    if low > high:
        raise ValueError("low can't be greater than high")
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Please type a whole number.")
        else:
            if low <= number <= high:
                return number
            print(f"It has to be between {low} and {high}.")


def show(movies) -> None:
    for number, movie in enumerate(movies, start=1):
        print(f"{number}. {movie}")


def add_movie(collection: Collection) -> None:
    title = input("Title: ")
    year = ask_int("Year: ", 1888, 2030)
    rating = ask_int("Rating (0-10): ", 0, 10)
    collection.add(Movie(title, year, rating))
    print(f"Added: {title}")


def rate_movie(collection: Collection) -> None:
    if not collection:
        print("The collection is empty.")
        return
    show(collection)
    number = ask_int("Which one? ", 1, len(collection))
    movie = collection.movies[number - 1]
    movie.rate(ask_int("New rating (0-10): ", 0, 10))
    print(f"{movie.title}: {movie.rating}")


def main() -> None:
    collection = load()
    print(collection)
    while True:
        print(MENU)
        option = ask_int("Option: ", 1, 6)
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
            show(collection.search(input("Search: ")))
        else:
            print("See you soon!")
            break
