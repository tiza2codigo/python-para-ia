import time

from cinebot.data import load_catalog
from cinebot.ml import cosine, movie_vectors

vectors = movie_vectors(load_catalog())
target = vectors[912]


def cosine_loop(vectors, target):
    sims = []
    for row in vectors:
        dot = norm_a = norm_b = 0.0
        for a, b in zip(row, target):
            dot += a * b
            norm_a += a * a
            norm_b += b * b
        sims.append(dot / (norm_a * norm_b) ** 0.5)
    return sims


for name, function in [("bucles", cosine_loop), ("NumPy", cosine)]:
    start = time.perf_counter()
    function(vectors, target)
    print(f"{name}: {(time.perf_counter() - start) * 1000:.1f} ms")
