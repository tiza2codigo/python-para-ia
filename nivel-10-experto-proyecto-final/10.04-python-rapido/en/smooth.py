import time

import numpy as np
from numba import njit


def smooth(ratings, alpha=0.01):
    trend = np.empty_like(ratings)
    level = ratings[0]
    for i in range(len(ratings)):
        level = alpha * ratings[i] + (1 - alpha) * level
        trend[i] = level
    return trend


fast_smooth = njit(smooth)
ratings = np.random.default_rng(42).uniform(0, 10, 1_000_000)
for name, function in [("Python", smooth), ("Numba, 1st", fast_smooth),
                       ("Numba, 2nd", fast_smooth)]:
    start = time.perf_counter()
    trend = function(ratings)
    print(f"{name:<11}{time.perf_counter() - start:7.3f} s  {trend[-1]:.4f}")
