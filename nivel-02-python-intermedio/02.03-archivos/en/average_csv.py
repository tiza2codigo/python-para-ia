import csv
from pathlib import Path

path = Path("movies.csv")
with open(path, encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

ratings = [float(row["rating"]) for row in rows]
average = sum(ratings) / len(ratings)
print("Movies:", len(rows))
print("Average rating:", round(average, 2))
