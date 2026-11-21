import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
loved, hated, liked = model.encode(
    ["me encantó", "lo odié", "me gustó mucho"])


def cosine(u, v):
    return u @ v / (np.linalg.norm(u) * np.linalg.norm(v))


print("me encantó / lo odié:", cosine(loved, hated).round(2))
print("me encantó / me gustó mucho:", cosine(loved, liked).round(2))
