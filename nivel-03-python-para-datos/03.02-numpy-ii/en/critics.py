import numpy as np

titles = np.array(["Coco", "Alien", "The Matrix", "Up", "Parasite", "Titanic"])
critics = np.array(["Elena", "Hugo", "Nora"])

# Rows: movies. Columns: critics.
a = np.array([
    [8.5, 6.0, 9.0],
    [8.0, 6.5, 7.5],
    [9.0, 7.0, 8.5],
    [8.5, 7.5, 9.5],
    [9.5, 7.5, 9.0],
    [7.0, 4.5, 8.0],
])
print(a.shape)
print(a.mean(axis=1).round(2))
print(a.mean(axis=0).round(2))

# Movies Hugo gives a 7 or more
print(titles[a[:, 1] >= 7])

# Min-max: each critic, from 0 to 1
norm = (a - a.min(axis=0)) / (a.max(axis=0) - a.min(axis=0))
print(a)
print(norm.round(2))

# How far each rating is from its movie's average
centered = a - a.mean(axis=1, keepdims=True)
print(centered.round(2))
