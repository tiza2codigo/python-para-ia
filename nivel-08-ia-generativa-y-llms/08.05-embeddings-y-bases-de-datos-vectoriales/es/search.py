import chromadb
from chromadb.utils import embedding_functions

embed = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="paraphrase-multilingual-MiniLM-L12-v2")
client = chromadb.PersistentClient(path="chroma")
collection = client.get_collection("synopses", embedding_function=embed)


def search(query, k=5, where=None):
    found = collection.query(query_texts=[query], n_results=k, where=where)
    metas, docs = found["metadatas"][0], found["documents"][0]
    for meta, doc, dist in zip(metas, docs, found["distances"][0]):
        title = f"{meta['title']} ({meta['genre']}, {meta['year']})"
        print(f"{1 - dist:.2f}  {title}")
        print("      " + doc.split(".")[0])


if __name__ == "__main__":
    search("una nave perdida en el espacio")
