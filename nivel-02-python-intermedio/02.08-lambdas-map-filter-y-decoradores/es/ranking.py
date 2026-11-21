from models import Movie

movies = [
    Movie("Matrix", 1999, 8.7),
    Movie("Titanic", 1997, 7.9),
    Movie("Coco", 2017, 8.4),
    Movie("Regreso al futuro", 1985, 9.1),
    Movie("El viaje de Chihiro", 2001, 8.7),
    Movie("Up", 2009, 8.0),
]

ranking = sorted(movies, key=lambda m: (-m.rating, m.title))
for m in ranking:
    print(m.rating, m.title)
