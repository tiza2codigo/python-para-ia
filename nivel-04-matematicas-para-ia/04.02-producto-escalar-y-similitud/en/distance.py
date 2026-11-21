import numpy as np

# action, comedy, romance, horror, emotion
movies = np.array([
    [0.3, 0.9, 0.1, 0.1, 0.8],  # Toy Story
    [0.7, 0.0, 0.0, 0.9, 0.6],  # Alien
    [0.3, 0.1, 1.0, 0.2, 0.9],  # Titanic
    [1.0, 0.1, 0.1, 0.3, 0.7],  # Mad Max
    [0.2, 0.7, 0.3, 0.1, 1.0],  # Coco
    [0.2, 0.0, 0.0, 1.0, 0.5],  # The Shining
])
titles = ["Toy Story", "Alien", "Titanic", "Mad Max", "Coco", "The Shining"]


def cosine(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))


def distance(a, b):
    return np.linalg.norm(a - b)


toy, coco = movies[0], movies[4]
intense = 2 * toy
print("distance:", distance(toy, coco).round(2), distance(toy, intense).round(2))
print("cosine:  ", cosine(toy, coco).round(2), cosine(toy, intense).round(2))
