import numpy as np


def softmax(x):
    e = np.exp(x - x.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)


def attention(Q, K, V, mask=None):
    scores = Q @ K.T / np.sqrt(K.shape[1])
    if mask is not None:
        scores = np.where(mask, -np.inf, scores)
    weights = softmax(scores)
    return weights @ V, weights


# X, Wq, Wk, and Wv: same as in episode 7.3
X = np.array([[0.1, 0.0, 0.9, 0.2],
              [0.9, 0.8, 0.1, 0.0],
              [0.0, 0.2, 0.7, 0.6],
              [0.7, 0.9, 0.0, 0.4]])
rng = np.random.default_rng(0)
Wq = rng.normal(size=(4, 4))
Wk = rng.normal(size=(4, 4))
Wv = rng.normal(size=(4, 4))
Q, K, V = X @ Wq, X @ Wk, X @ Wv

output, weights = attention(Q, K, V)
print(weights.round(2))
mask = np.triu(np.ones((4, 4), dtype=bool), k=1)
output, weights = attention(Q, K, V, mask)
print(weights.round(2))
