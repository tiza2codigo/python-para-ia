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


print("Alien vs. The Shining:", cosine(movies[1], movies[5]).round(2))
print("Alien vs. Coco:", cosine(movies[1], movies[4]).round(2))

sims = np.array([[cosine(a, b) for b in movies] for a in movies])
print(sims.round(2))

np.fill_diagonal(sims, 0)
i, j = np.unravel_index(sims.argmax(), sims.shape)
print("Most similar:", titles[i], "and", titles[j], sims[i, j].round(2))
