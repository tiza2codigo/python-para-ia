movies = {
    "Back to the Future": "sci-fi",
    "Titanic": "drama",
    "Toy Story": "animation",
    "The Matrix": "sci-fi",
    "Up": "animation",
}
counts = {}
for genre in movies.values():
    counts[genre] = counts.get(genre, 0) + 1
print(counts)
