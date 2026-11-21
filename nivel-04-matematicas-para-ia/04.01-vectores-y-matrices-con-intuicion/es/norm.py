import numpy as np

leo = np.array([0.9, 0.6, 0.1, 0.4, 0.5])
print(np.sqrt((leo ** 2).sum()))
print(np.linalg.norm(leo))
