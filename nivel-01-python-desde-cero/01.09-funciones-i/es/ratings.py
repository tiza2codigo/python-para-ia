def average_rating(ratings):
    if len(ratings) == 0:
        return 0.0
    return sum(ratings) / len(ratings)

movies = {
    "Regreso al futuro": [9, 8, 10, 7],
    "Órbita silenciosa": [6, 7, 5],
    "Marea roja": [],
}
for title, scores in movies.items():
    print(f"{title}: {average_rating(scores)}")
