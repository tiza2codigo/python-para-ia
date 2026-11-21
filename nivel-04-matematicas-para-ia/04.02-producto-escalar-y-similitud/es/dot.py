import numpy as np

leo = np.array([0.9, 0.6, 0.1, 0.4, 0.5])
mad_max = np.array([1.0, 0.1, 0.1, 0.3, 0.7])

print(leo * mad_max)
print((leo * mad_max).sum())
print(leo @ mad_max)
