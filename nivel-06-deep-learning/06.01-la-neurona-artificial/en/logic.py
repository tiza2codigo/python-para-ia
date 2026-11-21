import numpy as np


def step(z):
    return (z > 0).astype(int)


X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
w = np.array([1.0, 1.0])

print("AND:", step(X @ w - 1.5))
print("OR: ", step(X @ w - 0.5))

xor = np.array([0, 1, 1, 0])
values = np.arange(-2, 2.5, 0.5)
best = 0
for w1 in values:
    for w2 in values:
        for b in values:
            hits = (step(X @ [w1, w2] + b) == xor).sum()
            best = max(best, hits)
print("XOR, the best gets", best, "out of 4")
