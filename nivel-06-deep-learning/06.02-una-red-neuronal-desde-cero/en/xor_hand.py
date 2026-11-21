import numpy as np

def step(z):
    return (z > 0).astype(int)

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
W1 = np.array([[1, -1], [1, -1]])  # OR and NAND
b1 = np.array([-0.5, 1.5])
W2 = np.array([1, 1])              # AND
b2 = -1.5

h = step(X @ W1 + b1)
out = step(h @ W2 + b2)
for row in range(4):
    print(X[row], h[row], out[row])
