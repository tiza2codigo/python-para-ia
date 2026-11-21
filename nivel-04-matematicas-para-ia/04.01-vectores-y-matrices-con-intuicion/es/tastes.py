import numpy as np

titles = ["Toy Story", "Alien", "Titanic",
          "Mad Max: furia en la carretera", "Coco", "El resplandor"]
# acción, comedia, romance, miedo, emoción
movies = np.array([
    [0.3, 0.9, 0.1, 0.1, 0.8],
    [0.7, 0.0, 0.0, 0.9, 0.6],
    [0.3, 0.1, 1.0, 0.2, 0.9],
    [1.0, 0.1, 0.1, 0.3, 0.7],
    [0.2, 0.7, 0.3, 0.1, 1.0],
    [0.2, 0.0, 0.0, 1.0, 0.5],
])
leo = np.array([0.9, 0.6, 0.1, 0.4, 0.5])
ana = np.array([0.2, 0.5, 0.8, 0.0, 0.9])

people = np.array([leo, ana])
scores = people @ movies.T
print(people.shape, movies.T.shape, scores.shape)
print(scores.round(2))

best = scores.argmax(axis=1)
print(best)
for name, i in zip(["Leo", "Ana"], best):
    print(f"{name}: {titles[i]}")
