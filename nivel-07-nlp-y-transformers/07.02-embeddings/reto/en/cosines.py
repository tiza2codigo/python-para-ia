import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
loved, hated, liked = model.encode(
    ["I loved it", "I hated it", "I really liked it"])


def cosine(u, v):
    return u @ v / (np.linalg.norm(u) * np.linalg.norm(v))


print("I loved it / I hated it:", cosine(loved, hated).round(2))
print("I loved it / I really liked it:", cosine(loved, liked).round(2))
