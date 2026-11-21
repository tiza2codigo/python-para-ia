ratings = {
    "Órbita silenciosa": 7.4,
    "Regreso al futuro": 9.1,
    "Marea roja": 8.2,
}
best = ""
best_rating = 0
for title, rating in ratings.items():
    if rating > best_rating:
        best = title
        best_rating = rating
print("La mejor:", best, best_rating)
