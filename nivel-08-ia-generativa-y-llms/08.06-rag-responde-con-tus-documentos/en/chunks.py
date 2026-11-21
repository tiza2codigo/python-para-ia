import chromadb
import ollama
import pandas as pd
from chromadb.utils import embedding_functions

def chunk(text, size=40, overlap=10):
    words = text.split()
    step = size - overlap
    pieces = []
    for start in range(0, len(words) - overlap, step):
        pieces.append(" ".join(words[start:start + size]))
    return pieces

reviews = pd.read_csv("data/review_texts.csv")
top_id = reviews["movie_id"].value_counts().idxmax()
text = " ".join(reviews[reviews["movie_id"] == top_id]["text"])
pieces = chunk(text)
print(len(text.split()), "words →", len(pieces), "chunks")
print("1:", pieces[0])
print("2:", pieces[1])

embed = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="paraphrase-multilingual-MiniLM-L12-v2")
store = chromadb.EphemeralClient().create_collection(
    "long_text", embedding_function=embed,
    configuration={"hnsw": {"space": "cosine"}})
store.add(ids=[str(i) for i in range(len(pieces))], documents=pieces)

question = "What do the reviews say about the ending?"
RULES = "Answer only from the context, in two sentences."
for k in [2, 8]:
    found = store.query(query_texts=[question], n_results=k)["documents"][0]
    context = "\n---\n".join(found)
    prompt = f"Context:\n{context}\n\nQuestion: {question}"
    response = ollama.chat(model="qwen3:1.7b", think=False, messages=[
        {"role": "system", "content": RULES},
        {"role": "user", "content": prompt}],
        options={"temperature": 0, "seed": 42, "num_predict": 120})
    print(f"k={k}:", response.message.content)
