import numpy as np

tokens = ["el", "perro", "estaba", "cansado"]
# un embedding inventado de 4 números por token
X = np.array([[0.1, 0.0, 0.9, 0.2],
              [0.9, 0.8, 0.1, 0.0],
              [0.0, 0.2, 0.7, 0.6],
              [0.7, 0.9, 0.0, 0.4]])

rng = np.random.default_rng(0)
Wq = rng.normal(size=(4, 4))
Wk = rng.normal(size=(4, 4))
Wv = rng.normal(size=(4, 4))
Q, K, V = X @ Wq, X @ Wk, X @ Wv

d = K.shape[1]
scores = Q @ K.T / np.sqrt(d)
print(scores.round(2))

weights = np.exp(scores)
weights = weights / weights.sum(axis=1, keepdims=True)
print(weights.round(2))

output = weights @ V
print(output.shape)
print(output.round(2))


def softmax(x):
    e = np.exp(x - x.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)


weights = softmax(scores)
print(weights.sum(axis=1))

# máscara causal: True donde está el futuro
mask = np.triu(np.ones((4, 4), dtype=bool), k=1)
print(mask)
causal = softmax(np.where(mask, -np.inf, scores))
print(causal.round(2))
