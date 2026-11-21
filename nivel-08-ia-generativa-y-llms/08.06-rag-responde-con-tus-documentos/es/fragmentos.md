# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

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

SYSTEM = ("Eres CineBot. Responde solo con la información del contexto, "
          "en dos o tres frases. Cita el movie_id de cada película "
          "entre corchetes, así: [12].")

def retrieve(question, k=5):
    found = cards.query(query_texts=[question], n_results=k)
    return found["documents"][0], found["metadatas"][0]

def answer(question, k=5):
    docs, metas = retrieve(question, k)
    context = "\n".join(f"[{m['movie_id']}] {d}" for d, m in zip(docs, metas))
    prompt = f"Contexto:\n{context}\n\nPregunta: {question}"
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
