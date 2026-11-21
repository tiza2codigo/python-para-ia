import numpy as np


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


# rating / 10, hours, friends coming
x = np.array([0.8, 2.0, 1.0])
w = np.array([6.0, -2.0, 1.5])
b = -1.0

z = x @ w + b
print("z:", round(z, 2))
print("watch it?", round(sigmoid(z), 2))

# five movies, one per row
X = np.array([[0.8, 2.0, 1.0],
              [0.9, 3.1, 0.0],
              [0.5, 1.5, 1.0],
              [0.7, 1.6, 0.0],
              [0.6, 2.4, 1.0]])
print(sigmoid(X @ w + b).round(2))

# a layer: 3 neurons, one column each
W = np.array([[6.0, 10.0, 0.0],
              [-2.0, 0.0, -3.0],
              [1.5, 0.0, 2.0]])
B = np.array([-1.0, -7.0, 5.0])
H = sigmoid(X @ W + B)
print(H.round(2))

# the output neuron weighs the three votes
v = np.array([2.0, 1.0, 1.0])
print(sigmoid(H @ v - 2.0).round(2))
