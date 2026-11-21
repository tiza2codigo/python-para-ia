movies = {
    "Regreso al futuro": "ciencia ficción",
    "Titanic": "drama",
    "Toy Story": "animación",
    "Matrix": "ciencia ficción",
    "Up": "animación",
}
counts = {}
for genre in movies.values():
    counts[genre] = counts.get(genre, 0) + 1
print(counts)
