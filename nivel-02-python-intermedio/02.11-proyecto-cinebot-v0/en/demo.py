from cinebot.models import Collection, Movie

mine = Collection("My favorites")
mine.add(Movie("The Matrix", 1999, 8.7))
mine.add(Movie("Coco", 2017, 8.4))
mine.add(Movie("Back to the Future", 1985, 9.1))
print(mine)
for movie in mine.best(2):
    print(movie)
