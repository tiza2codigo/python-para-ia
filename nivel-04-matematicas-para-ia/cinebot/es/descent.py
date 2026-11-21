import numpy as np

# Datos inventados: semanas en cartel y miles de entradas
rng = np.random.default_rng(42)
weeks = np.arange(1, 11)
tickets = (12 - 0.9 * weeks + rng.normal(0, 0.6, 10)).round(1)
print(tickets)

w, b = 0.0, 0.0
lr = 0.02

for step in range(1001):
    error = w * weeks + b - tickets
    mse = (error ** 2).mean()
    if step in (0, 1, 10, 100, 1000):
        print(f"{step:>4}  w={w:.4g}  b={b:.4g}  mse={mse:.4g}")
    dw = 2 * (error * weeks).mean()
    db = 2 * error.mean()
    w = w - lr * dw
    b = b - lr * db

print("descenso:", round(w, 3), round(b, 3))
print("polyfit:", np.polyfit(weeks, tickets, 1).round(3))
print("semana 11:", round(w * 11 + b, 2))
