import json
from pathlib import Path

path = Path("movies.json")
if path.exists():
    with open(path, encoding="utf-8") as f:
        movies = json.load(f)
else:
    movies = []

print("Cargadas:", len(movies))
for movie in movies:
    print(f"{movie['title']} ({movie['year']}): {movie['rating']}")
