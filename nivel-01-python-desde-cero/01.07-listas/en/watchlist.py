# My movie watchlist
movies = ["The Matrix", "Coco", "Titanic"]
movies.append("Back to the Future")
movies.append("Alien")
movies.remove("Coco")  # already watched it
movies.sort()
print("To watch:", len(movies))
for number, title in enumerate(movies, start=1):
    print(f"{number}. {title}")
