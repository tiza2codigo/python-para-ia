import chromadb
import pandas as pd
from chromadb.utils import embedding_functions

embed = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="paraphrase-multilingual-MiniLM-L12-v2")
client = chromadb.PersistentClient(path="chroma")
reviews = client.get_or_create_collection(
    "reviews", embedding_function=embed,
    configuration={"hnsw": {"space": "cosine"}})

data = pd.read_csv("data/review_texts.csv")
for start in range(0, len(data), 5000):  # Chroma: unas 5.000 por tanda
    part = data.iloc[start:start + 5000]
    reviews.add(ids=part["review_id"].astype(str).tolist(),
                documents=part["text"].tolist(),
                metadatas=part[["movie_id", "stars"]].to_dict("records"))
print(reviews.count(), "reseñas")

found = reviews.query(query_texts=["actuaciones flojas"], n_results=5)
for text, meta in zip(found["documents"][0], found["metadatas"][0]):
    print(meta["stars"], "estrellas ·", text)
