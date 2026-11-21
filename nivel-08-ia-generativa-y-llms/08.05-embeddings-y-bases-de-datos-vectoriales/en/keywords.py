import pandas as pd

movies = pd.read_csv("data/movies.csv")
synopses = pd.read_csv("data/synopses.csv").merge(movies, on="movie_id")

query = "a ship lost in space"
for text in [query, *query.split()]:
    hits = synopses[synopses["synopsis"].str.contains(text, case=False)]
    genres = hits["genre"].value_counts().head(2).to_dict()
    print(f"{text!r:34} {len(hits):5}  {genres}")
