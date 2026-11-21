import numpy as np
from cinebot.data import load_catalog

df = load_catalog()
hours = (df["duration_min"] / 60).to_numpy()
rating = df["rating"].to_numpy()

w, b = 0.0, 0.0
lr = 0.1

for step in range(5001):
    error = w * hours + b - rating
    mse = (error ** 2).mean()
    if step in (0, 1, 10, 100, 1000, 5000):
        print(f"{step:>4}  w={w:.4g}  b={b:.4g}  mse={mse:.4g}")
    dw = 2 * (error * hours).mean()
    db = 2 * error.mean()
    w = w - lr * dw
    b = b - lr * db

print("descenso:", round(w, 3), round(b, 3))
print("polyfit:", np.polyfit(hours, rating, 1).round(3))
print("siempre la media:", round(rating.var(), 3))
