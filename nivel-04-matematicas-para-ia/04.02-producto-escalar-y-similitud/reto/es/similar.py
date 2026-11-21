import numpy as np

titles = ["Toy Story", "Alien", "Titanic", "Mad Max", "Coco", "El resplandor"]
movies = np.array([
    [0.3, 0.9, 0.1, 0.1, 0.8],
    [0.7, 0.0, 0.0, 0.9, 0.6],
    [0.3, 0.1, 1.0, 0.2, 0.9],
    [1.0, 0.1, 0.1, 0.3, 0.7],
    [0.2, 0.7, 0.3, 0.1, 1.0],
    [0.2, 0.0, 0.0, 1.0, 0.5],
])


def cosine(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))


def most_similar(title, k):
    i = titles.index(title)
    scores = np.array([cosine(movies[i], m) for m in movies])
    result = []
    for j in scores.argsort()[::-1]:
        if j != i:
            result.append(titles[j])
    return result[:k]


print(most_similar("Alien", 2))
print(most_similar("Coco", 3))
