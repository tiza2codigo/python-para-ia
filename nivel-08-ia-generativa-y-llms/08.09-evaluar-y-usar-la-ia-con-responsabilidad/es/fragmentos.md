# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `rag.py` · `1_rag`

```python
import chromadb
import ollama
from sentence_transformers import SentenceTransformer

SYSTEM = ("Eres CineBot, un asistente de cine. Responde en dos o tres frases, "
          "usando solo las fichas del contexto. Escribe los títulos entre comillas. "
          "Si la respuesta no está en el contexto, di: No lo sé. "
          "Si la pregunta no es de cine, di: Solo hablo de cine. "
          "Responde en el idioma de la pregunta.")

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
collection = chromadb.PersistentClient("chroma").get_collection("cards")

def answer(question, k=5, extra=()):
    vector = model.encode([question])
    found = collection.query(query_embeddings=vector, n_results=k)
    context = "\n\n".join([*found["documents"][0], *extra])
    prompt = f"Contexto:\n{context}\n\nPregunta: {question}"
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": prompt}]
    options = {"temperature": 0, "seed": 42, "num_predict": 200}
    r = ollama.chat("qwen3:1.7b", messages, options=options, think=False)
    return {"answer": r.message.content,
            "sources": [m["title"] for m in found["metadatas"][0]]}
```
