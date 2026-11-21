from cinebot.ml import recommend, similar_movies

similar = similar_movies("La sombra fría")
print(similar[["title", "genre", "year", "similarity"]].round(3))

liked = recommend("La sombra fría")
print(liked[["title", "genre", "year", "like"]].round(2))
