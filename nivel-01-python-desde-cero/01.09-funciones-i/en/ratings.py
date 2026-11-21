def average_rating(ratings):
    if len(ratings) == 0:
        return 0.0
    return sum(ratings) / len(ratings)

movies = {
    "Back to the Future": [9, 8, 10, 7],
    "Silent Orbit": [6, 7, 5],
    "Red Tide": [],
}
for title, scores in movies.items():
    print(f"{title}: {average_rating(scores)}")
