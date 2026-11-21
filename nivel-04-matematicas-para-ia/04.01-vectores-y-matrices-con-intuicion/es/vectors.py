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
print(movies.shape, leo.shape)
print(leo + ana)
print(0.5 * (leo + ana))

scores = movies @ leo
print(scores)

order = scores.argsort()[::-1]
print(order)
for i in order:
    print(f"{scores[i]:.2f}  {titles[i]}")
