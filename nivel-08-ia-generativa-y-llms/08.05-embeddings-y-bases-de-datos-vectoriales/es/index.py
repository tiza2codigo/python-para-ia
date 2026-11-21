import time

import chromadb
import pandas as pd
from chromadb.utils import embedding_functions

movies = pd.read_csv("data/movies.csv")
synopses = pd.read_csv("data/synopses.csv").merge(movies, on="movie_id")

embed = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="paraphrase-multilingual-MiniLM-L12-v2")
client = chromadb.PersistentClient(path="chroma")
collection = client.get_or_create_collection(
    "synopses",
    embedding_function=embed,
    configuration={"hnsw": {"space": "cosine"}},
)

columns = ["movie_id", "title", "genre", "year"]
start = time.perf_counter()
collection.add(
    ids=synopses["movie_id"].astype(str).tolist(),
    documents=synopses["synopsis"].tolist(),
    metadatas=synopses[columns].to_dict("records"),
)
seconds = time.perf_counter() - start
print(f"{collection.count()} sinopsis indexadas en {seconds:.0f} s")
