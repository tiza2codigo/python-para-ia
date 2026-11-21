import numpy as np

r = np.array([8.4, 6.9, 7.8, 4.5, 9.1, 7.0, 5.5, 3.8, 7.3, 8.8])

print("Más de 7:", (r > 7).sum())
print("Su media:", r[r > 7].mean().round(2))
print(np.where(r >= 5, "aprobada", "suspensa"))
