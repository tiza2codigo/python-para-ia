# My movie collection
movies = [
    {"title": "The Matrix", "year": 1999, "rating": 8.7},
    {"title": "Titanic", "year": 1997, "rating": 7.9},
    {"title": "Coco", "year": 2017, "rating": 8.4},
    {"title": "Back to the Future", "year": 1985, "rating": 9.1},
    {"title": "Alien", "year": 1979, "rating": 7.5},
    {"title": "Up", "year": 2009, "rating": 8.0},
]

# Pairs where the older movie has the better rating
pairs = []
for old in movies:
    for new in movies:
        is_older = old["year"] < new["year"]
        is_better = old["rating"] > new["rating"]
        if is_older and is_better:
            pairs.append((old["title"], new["title"]))
print(len(pairs), pairs[0])
