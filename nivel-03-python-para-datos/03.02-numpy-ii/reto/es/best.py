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

best = a.mean(axis=1).argmax()
harsh = a.mean(axis=0).argmin()
print("Mejor película:", titles[best])
print("Crítico más duro:", critics[harsh])
