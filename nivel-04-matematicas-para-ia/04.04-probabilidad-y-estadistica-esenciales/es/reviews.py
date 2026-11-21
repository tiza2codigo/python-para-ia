import numpy as np

# 1. Frecuencias naturales: 1.000 reseñas
reviews = 1000
fake = 20
caught = fake * 0.9  # el detector caza 18
false_alarms = (reviews - fake) * 0.05  # y marca 49 por error
print("marcadas:", caught + false_alarms)
print("P(falsa | marcada):", round(caught / (caught + false_alarms), 3))

# 2. Simulación: 100.000 reseñas
rng = np.random.default_rng(42)
n = 100_000
is_fake = rng.random(n) < 0.02
flagged = np.where(is_fake, rng.random(n) < 0.9, rng.random(n) < 0.05)
print("falsas:", is_fake.sum(), "marcadas:", flagged.sum())
print("P(falsa | marcada):", is_fake[flagged].mean().round(3))
