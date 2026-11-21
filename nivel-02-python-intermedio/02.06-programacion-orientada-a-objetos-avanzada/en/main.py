from models import Movie, Series

friends = Series("Friends", 1994, 8.9, 10)
matrix = Movie("The Matrix", 1999, 8.7)
print(friends)
print(friends.is_classic(2000))
print(isinstance(friends, Movie))
print(isinstance(matrix, Series))
