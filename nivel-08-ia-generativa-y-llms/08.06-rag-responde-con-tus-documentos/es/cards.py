import time
import pandas as pd
import chromadb
from chromadb.utils import embedding_functions

embed = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="paraphrase-multilingual-MiniLM-L12-v2")
client = chromadb.PersistentClient(path="chroma")

movies = pd.read_csv("data/movies.csv")
synopses = pd.read_csv("data/synopses.csv")
reviews = pd.read_csv("data/review_texts.csv")

counts = reviews["movie_id"].value_counts()
cards = movies.merge(synopses, on="movie_id")
cards = cards[cards["movie_id"].map(counts) >= 2]
by_movie = reviews.groupby("movie_id")["text"]
two_reviews = by_movie.agg(lambda t: " ".join(t.head(2)))
cards["reviews"] = cards["movie_id"].map(two_reviews)

def make_card(row):
    return (f"Película de {row.genre.lower()}: {row.title} ({row.year}), "
            f"nota {row.rating}. {row.synopsis} Reseñas: {row.reviews}")

cards["card"] = cards.apply(make_card, axis=1)
print(cards["card"].iloc[0])

collection = client.get_or_create_collection(
    "cards", embedding_function=embed,
    configuration={"hnsw": {"space": "cosine"}})
meta = cards[["movie_id", "title", "genre", "rating"]]
start = time.perf_counter()
collection.add(ids=cards["movie_id"].astype(str).tolist(),
               documents=cards["card"].tolist(),
               metadatas=meta.to_dict("records"))
seconds = round(time.perf_counter() - start)
print(collection.count(), "fichas en", seconds, "segundos")
