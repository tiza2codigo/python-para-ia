import chromadb
import pandas as pd
from sentence_transformers import SentenceTransformer

movies = pd.read_csv("data/movies.csv")
synopses = pd.read_csv("data/synopses.csv")
reviews = pd.read_csv("data/review_texts.csv")
two = reviews.groupby("movie_id")["text"].apply(lambda t: " ".join(t.head(2)))
cards = movies.merge(synopses, on="movie_id")
cards["reviews"] = cards["movie_id"].map(two).fillna("No reviews.")

def make_card(row):
    return (f"{row.title} ({row.year}). Genre: {row.genre}. Rating: {row.rating}.\n"
            f"Synopsis: {row.synopsis}\nReviews: {row.reviews}")

cards["card"] = cards.apply(make_card, axis=1)
model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
client = chromadb.PersistentClient("chroma")
collection = client.get_or_create_collection("cards", configuration={"hnsw": {"space": "cosine"}})
collection.add(ids=cards["movie_id"].astype(str).tolist(), documents=cards["card"].tolist(),
               embeddings=model.encode(cards["card"].tolist()),
               metadatas=cards[["movie_id", "title", "genre", "rating"]].to_dict("records"))
print(collection.count())
