import numpy as np

rng = np.random.default_rng(42)
d = rng.integers(80, 181, 1_000_000)

print(d[:5])
print("Mean in hours:", (d / 60).mean())
print("Total hours:", d.sum() / 60)
