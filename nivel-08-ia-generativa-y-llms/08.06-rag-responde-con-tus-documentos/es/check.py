import sys
import pandas as pd

movies = pd.read_csv("data/movies.csv")
for title in sys.argv[1:]:
    found = movies[movies["title"] == title]
    if found.empty:
        print(f"{title}: no está en el catálogo")
    else:
        row = found.iloc[0]
        print(f"{title}: [{row.movie_id}] {row.genre} · {row.rating}")
