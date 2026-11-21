from cinebot.models import Collection, Movie

mine = Collection("Mis favoritas")
mine.add(Movie("Matrix", 1999, 8.7))
mine.add(Movie("Coco", 2017, 8.4))
mine.add(Movie("Regreso al futuro", 1985, 9.1))
print(mine)
for movie in mine.best(2):
    print(movie)
