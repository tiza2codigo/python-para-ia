# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `rag.py` · `rag`

```python
import sys
import ollama
import chromadb
from chromadb.utils import embedding_functions

embed = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="paraphrase-multilingual-MiniLM-L12-v2")
client = chromadb.PersistentClient(path="chroma")
cards = client.get_collection("cards", embedding_function=embed)

SYSTEM = ("You are CineBot. Answer only with information from the context, "
          "in two or three sentences. Cite the movie_id of each movie "
          "in square brackets, like this: [12].")

def retrieve(question, k=5):
    found = cards.query(query_texts=[question], n_results=k)
    return found["documents"][0], found["metadatas"][0]

def answer(question, k=5):
    docs, metas = retrieve(question, k)
    context = "\n".join(f"[{m['movie_id']}] {d}" for d, m in zip(docs, metas))
    prompt = f"Context:\n{context}\n\nQuestion: {question}"
    response = ollama.chat(model="qwen3:1.7b", think=False, messages=[
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": prompt}],
        options={"temperature": 0, "seed": 42, "num_predict": 200})
    return response.message.content

question = sys.argv[1]
docs, metas = retrieve(question)
for m in metas:
    print(f"[{m['movie_id']}] {m['title']} · {m['genre']} · {m['rating']}")
print()
print(answer(question))
```
