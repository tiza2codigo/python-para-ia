import numpy as np

# XOR: las cuatro entradas y sus respuestas
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

# Pesos al azar, con semilla fija
rng = np.random.default_rng(42)
hidden = 4
W1 = rng.normal(0, 1, (2, hidden))
b1 = np.zeros(hidden)
W2 = rng.normal(0, 1, (hidden, 1))
b2 = np.zeros(1)
lr = 0.5

for epoch in range(10001):
    # Hacia delante
    h = sigmoid(X @ W1 + b1)
    p = sigmoid(h @ W2 + b2)
    loss = ((p - y) ** 2).mean()
    if epoch % 1000 == 0:
        accuracy = ((p > 0.5) == y).mean()
        print(f"época {epoch:>5}  pérdida {loss:.4f}  accuracy {accuracy:.2f}")
        if accuracy == 1.0:
            break
    # Hacia atrás: repartir la culpa
    dp = 2 * (p - y) / len(X)
    dz2 = dp * p * (1 - p)
    dW2 = h.T @ dz2
    db2 = dz2.sum(axis=0)
    dh = dz2 @ W2.T
    dz1 = dh * h * (1 - h)
    dW1 = X.T @ dz1
    db1 = dz1.sum(axis=0)
    # Descenso de gradiente
    W1 -= lr * dW1
    b1 -= lr * db1
    W2 -= lr * dW2
    b2 -= lr * db2

print("parada en la época", epoch)
print("predicciones:", p.round(3).ravel())
