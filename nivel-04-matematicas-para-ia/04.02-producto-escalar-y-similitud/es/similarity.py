import numpy as np

# acción, comedia, romance, miedo, emoción
movies = np.array([
    [0.3, 0.9, 0.1, 0.1, 0.8],  # Toy Story
    [0.7, 0.0, 0.0, 0.9, 0.6],  # Alien
    [0.3, 0.1, 1.0, 0.2, 0.9],  # Titanic
    [1.0, 0.1, 0.1, 0.3, 0.7],  # Mad Max
    [0.2, 0.7, 0.3, 0.1, 1.0],  # Coco
    [0.2, 0.0, 0.0, 1.0, 0.5],  # El resplandor
])
titles = ["Toy Story", "Alien", "Titanic", "Mad Max", "Coco", "El resplandor"]


def cosine(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))


print("Alien y El resplandor:", cosine(movies[1], movies[5]).round(2))
print("Alien y Coco:", cosine(movies[1], movies[4]).round(2))

sims = np.array([[cosine(a, b) for b in movies] for a in movies])
print(sims.round(2))

np.fill_diagonal(sims, 0)
i, j = np.unravel_index(sims.argmax(), sims.shape)
print("Las que más se parecen:", titles[i], "y", titles[j], sims[i, j].round(2))
