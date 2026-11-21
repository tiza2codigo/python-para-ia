import csv
import random

with open("big_movies.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["title", "year", "rating"])
    for i in range(1_000_000):
        year = random.randint(1950, 2024)
        rating = round(random.uniform(1, 10), 1)
        writer.writerow([f"Película {i}", year, rating])
print("Hecho: big_movies.csv")
