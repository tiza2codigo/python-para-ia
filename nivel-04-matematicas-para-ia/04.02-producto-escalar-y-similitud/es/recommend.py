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


liked = titles.index("Mad Max")
scores = np.array([cosine(movies[liked], m) for m in movies])
print(scores.round(2))

order = scores.argsort()[::-1]
for k in order[1:4]:
    print(titles[k], scores[k].round(2))
