# Mi colección de películas
movies = [
    {"title": "Matrix", "year": 1999, "rating": 8.7},
    {"title": "Titanic", "year": 1997, "rating": 7.9},
    {"title": "Coco", "year": 2017, "rating": 8.4},
    {"title": "Regreso al futuro", "year": 1985, "rating": 9.1},
    {"title": "Alien", "year": 1979, "rating": 7.5},
    {"title": "Up", "year": 2009, "rating": 8.0},
]

pairs = [(a["title"], b["title"]) for a in movies for b in movies if a["year"] < b["year"] if a["rating"] > b["rating"]]
print(len(pairs), pairs[0])
