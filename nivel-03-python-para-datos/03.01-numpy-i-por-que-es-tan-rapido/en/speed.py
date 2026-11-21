import time

import numpy as np

# One million random ratings, from 0 to 10
rng = np.random.default_rng(42)
ratings = rng.uniform(0, 10, 1_000_000)
ratings_list = ratings.tolist()

# 1. With a loop, one rating at a time
start = time.perf_counter()
stars = []
for rating in ratings_list:
    stars.append(rating / 2)
total = sum(stars)
loop_time = time.perf_counter() - start

# 2. With NumPy, the whole array at once
start = time.perf_counter()
stars_np = ratings / 2
total_np = stars_np.sum()
numpy_time = time.perf_counter() - start

print(f"Loop:  {total:.1f} stars in {loop_time:.4f} s")
print(f"NumPy: {total_np:.1f} stars in {numpy_time:.4f} s")
print(f"NumPy is {loop_time / numpy_time:.0f} times faster")
