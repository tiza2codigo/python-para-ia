ratings = {
    "Silent Orbit": 7.4,
    "Back to the Future": 9.1,
    "Red Tide": 8.2,
}
best = ""
best_rating = 0
for title, rating in ratings.items():
    if rating > best_rating:
        best = title
        best_rating = rating
print("Best:", best, best_rating)
