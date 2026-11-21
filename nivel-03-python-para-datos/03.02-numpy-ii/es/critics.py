import numpy as np

titles = np.array(["Coco", "Alien", "Matrix", "Up", "Parásitos", "Titanic"])
critics = np.array(["Elena", "Hugo", "Nora"])

# Filas: películas. Columnas: críticos.
a = np.array([
    [8.5, 6.0, 9.0],
    [8.0, 6.5, 7.5],
    [9.0, 7.0, 8.5],
    [8.5, 7.5, 9.5],
    [9.5, 7.5, 9.0],
    [7.0, 4.5, 8.0],
])
print(a.shape)
print(a.mean(axis=1).round(2))
print(a.mean(axis=0).round(2))

# Películas a las que Hugo pone un 7 o más
print(titles[a[:, 1] >= 7])

# Min-max: cada crítico, de 0 a 1
norm = (a - a.min(axis=0)) / (a.max(axis=0) - a.min(axis=0))
print(a)
print(norm.round(2))

# Cuánto se aparta cada nota de la media de su película
centered = a - a.mean(axis=1, keepdims=True)
print(centered.round(2))
