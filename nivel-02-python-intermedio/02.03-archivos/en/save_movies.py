import json
from pathlib import Path

movies = [
    {"title": "Back to the Future", "year": 1985, "rating": 9.1},
    {"title": "Silent Orbit", "year": 2024, "rating": 7.4},
    {"title": "Red Tide", "year": 2025, "rating": 8.2},
]

path = Path("movies.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(movies, f, indent=2, ensure_ascii=False)
print("Saved:", len(movies))
