# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `rag.py` · `1_rag`

```python
import chromadb
import ollama
from sentence_transformers import SentenceTransformer

SYSTEM = ("You are CineBot, a movie assistant. Answer in two or three sentences, "
          "using only the cards in the context. Put every title in quotes. "
          "If the answer is not in the context, say: I don't know. "
          "If the question is not about movies, say: I only talk about movies. "
          "Answer in the language of the question.")

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
collection = chromadb.PersistentClient("chroma").get_collection("cards")

def answer(question, k=5, extra=()):
    vector = model.encode([question])
    found = collection.query(query_embeddings=vector, n_results=k)
    context = "\n\n".join([*found["documents"][0], *extra])
    prompt = f"Context:\n{context}\n\nQuestion: {question}"
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": prompt}]
    options = {"temperature": 0, "seed": 42, "num_predict": 200}
    r = ollama.chat("qwen3:1.7b", messages, options=options, think=False)
    return {"answer": r.message.content,
            "sources": [m["title"] for m in found["metadatas"][0]]}
```
