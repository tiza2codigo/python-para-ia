movie = {
    "title": "Back to the Future",
    "year": 1985,
    "minutes": 116,
    "rating": 8.5,
}
movie["rating"] = 9.1
movie["seen"] = True
print(movie["title"], movie["year"])
for key, value in movie.items():
    print(f"{key}: {value}")
