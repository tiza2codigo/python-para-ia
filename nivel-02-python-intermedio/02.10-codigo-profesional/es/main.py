from cinebot.models import Movie

year = int(input("Año de estreno: "))
movie = Movie("Coco", year, 8.4)
print(movie.is_classic())
