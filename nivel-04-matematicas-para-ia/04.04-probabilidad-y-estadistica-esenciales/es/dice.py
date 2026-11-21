import numpy as np

rng = np.random.default_rng(42)
n_dice = 10
rolls = rng.integers(1, 7, size=(10_000, n_dice)).sum(axis=1)

values, counts = np.unique(rolls, return_counts=True)
for value, count in zip(values, counts):
    if count >= 50:
        print(f"{value:3} {'#' * (count // 50)}")

print("media:", rolls.mean().round(2), "desviación:", rolls.std().round(2))
within = abs(rolls - rolls.mean()) <= rolls.std()
print("a una desviación o menos:", within.mean())
