import pandas as pd

from cinebot.data import load_catalog

likes = pd.read_csv("data/leo_likes.csv")
seen = likes.merge(load_catalog(), on="movie_id")
titles = ["Iris's Trace", "The Mirror of the Ice"]
print(seen[seen["title"].isin(titles)][["title", "liked"]])
