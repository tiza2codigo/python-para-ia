movies = ["The Matrix", "Coco", "Titanic"]
it = iter(movies)
while True:
    try:
        movie = next(it)
    except StopIteration:
        break
    print(movie)
