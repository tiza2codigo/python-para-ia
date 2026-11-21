import numpy as np

leo = np.array([0.9, 0.6, 0.1, 0.4, 0.5])

# Pythagoras: square root of the sum of squares
by_hand = np.sqrt((leo ** 2).sum())
print("By hand:", by_hand)
print("NumPy:  ", np.linalg.norm(leo))
