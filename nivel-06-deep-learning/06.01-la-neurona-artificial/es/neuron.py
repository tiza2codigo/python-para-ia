import numpy as np


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


# nota / 10, horas y si vienen amigos
x = np.array([0.8, 2.0, 1.0])
w = np.array([6.0, -2.0, 1.5])
b = -1.0

z = x @ w + b
print("z:", round(z, 2))
print("¿la veo?", round(sigmoid(z), 2))

# cinco películas, una por fila
X = np.array([[0.8, 2.0, 1.0],
              [0.9, 3.1, 0.0],
              [0.5, 1.5, 1.0],
              [0.7, 1.6, 0.0],
              [0.6, 2.4, 1.0]])
print(sigmoid(X @ w + b).round(2))

# una capa: 3 neuronas, una columna cada una
W = np.array([[6.0, 10.0, 0.0],
              [-2.0, 0.0, -3.0],
              [1.5, 0.0, 2.0]])
B = np.array([-1.0, -7.0, 5.0])
H = sigmoid(X @ W + B)
print(H.round(2))

# la neurona de salida pondera los tres votos
v = np.array([2.0, 1.0, 1.0])
print(sigmoid(H @ v - 2.0).round(2))
