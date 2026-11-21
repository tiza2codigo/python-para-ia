from cinebot.ml import recommend, similar_movies

similar = similar_movies("The Cold Shadow")
print(similar[["title", "genre", "year", "similarity"]].round(3))

liked = recommend("The Cold Shadow")
print(liked[["title", "genre", "year", "like"]].round(2))
