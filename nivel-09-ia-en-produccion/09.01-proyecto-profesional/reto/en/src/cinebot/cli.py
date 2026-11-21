import logging
import sys

import pandas as pd

from cinebot.config import settings
from cinebot.ml import movie_reviews, recommend
from cinebot.models import Collection, Movie
from cinebot.storage import load, save
from cinebot.vision import predict_poster

MENU = ("1 Add · 2 List · 3 Rate · 4 Best · 5 Search\n"
        "6 Recommend · 7 Guess genre · 8 Reviews · 9 Quit")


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


def recommend_movies() -> None:
    title = input("Catalog movie: ")
    try:
        movies = recommend(title)
    except KeyError:
        print("That movie isn't in the catalog.")
        return
    if movies.empty:
        print("You won't like any of the similar ones.")
    for m in movies.itertuples():
        people = "no reviews"
        if pd.notna(m.positive):
            people = f"{m.positive:.0%} of {m.reviews:.0f}"
        print(f"{m.title} ({m.year}) · {m.like:.0%} · people: {people}")


def guess_genre() -> None:
    path = input("Poster path: ")
    try:
        genre, prob = predict_poster(path)
    except FileNotFoundError:
        print("I can't find that file.")
        return
    print(f"Looks like {genre}, at {prob:.0%}")

def people_say() -> None:
    title = input("Catalog movie: ")
    try:
        reviews = movie_reviews(title)
    except KeyError:
        print("That movie isn't in the catalog.")
        return
    if reviews.empty:
        print("No reviews yet.")
        return
    positive = (reviews["predicted"] == "positive").mean()
    print(f"{len(reviews)} reviews · {positive:.0%} positive")
    for text in reviews["text"].head(2):
        print(f'  "{text}"')


def chat() -> None:
    from cinebot.assistant import answer

    print("CineBot: Hi! What do you feel like watching? (quit to finish)")
    while True:
        question = input("You: ")
        if question.lower() == "quit":
            break
        print(f"CineBot: {answer(question)}")


def main() -> None:
    logging.basicConfig(
        level=settings.log_level, datefmt="%H:%M:%S",
        format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    for name in ["httpx", "httpx2", "sentence_transformers"]:
        logging.getLogger(name).setLevel(logging.WARNING)
    if sys.argv[1:] == ["chat"]:
        chat()
        return
    collection = load()
    print(collection)
    while True:
        print(MENU)
        option = ask_int("Option: ", 1, 9)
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
        elif option == 6:
            recommend_movies()
        elif option == 7:
            guess_genre()
        elif option == 8:
            people_say()
        else:
            print("See you soon!")
            break
