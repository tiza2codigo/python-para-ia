from models import Collection, Movie

mine = Collection("My favorites")
mine.add(Movie("The Matrix", 1999, 8.7))
mine.add(Movie("Coco", 2017, 8.4))
mine.add(Movie("Titanic", 1997, 7.9))
for movie in mine.best(2):
    print(movie.title, movie.rating)
print("Coco" in mine)
print("Alien" in mine)
