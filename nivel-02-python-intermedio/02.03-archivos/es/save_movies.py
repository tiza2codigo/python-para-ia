import json
from pathlib import Path

movies = [
    {"title": "Regreso al futuro", "year": 1985, "rating": 9.1},
    {"title": "Órbita silenciosa", "year": 2024, "rating": 7.4},
    {"title": "Marea roja", "year": 2025, "rating": 8.2},
]

path = Path("movies.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(movies, f, indent=2, ensure_ascii=False)
print("Guardadas:", len(movies))
