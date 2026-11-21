import numpy as np

rng = np.random.default_rng(42)
d = rng.integers(80, 181, 1_000_000)

print(d[:5])
print("Media en horas:", (d / 60).mean())
print("Horas seguidas:", d.sum() / 60)
