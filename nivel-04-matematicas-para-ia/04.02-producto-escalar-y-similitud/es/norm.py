import numpy as np

leo = np.array([0.9, 0.6, 0.1, 0.4, 0.5])

# Pitágoras: raíz de la suma de los cuadrados
by_hand = np.sqrt((leo ** 2).sum())
print("A mano:", by_hand)
print("NumPy: ", np.linalg.norm(leo))
