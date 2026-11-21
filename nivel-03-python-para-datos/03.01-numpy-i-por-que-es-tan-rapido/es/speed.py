import time

import numpy as np

# Un millón de notas al azar, de 0 a 10
rng = np.random.default_rng(42)
ratings = rng.uniform(0, 10, 1_000_000)
ratings_list = ratings.tolist()

# 1. Con un bucle, nota a nota
start = time.perf_counter()
stars = []
for rating in ratings_list:
    stars.append(rating / 2)
total = sum(stars)
loop_time = time.perf_counter() - start

# 2. Con NumPy, todo el array a la vez
start = time.perf_counter()
stars_np = ratings / 2
total_np = stars_np.sum()
numpy_time = time.perf_counter() - start

print(f"Bucle: {total:.1f} estrellas en {loop_time:.4f} s")
print(f"NumPy: {total_np:.1f} estrellas en {numpy_time:.4f} s")
print(f"NumPy es {loop_time / numpy_time:.0f} veces más rápido")
