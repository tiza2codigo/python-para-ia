from cinebot.models import Movie

year = int(input("Release year: "))
movie = Movie("Coco", year, 8.4)
print(movie.is_classic())
