# 5.6 · Árboles y bosques / Trees and Forests

[Castellano](#castellano) · [English](#english) · [← Machine learning clásico / Classical Machine Learning](../README.md)

## Castellano

**5.6 · Árboles y bosques**

### Qué aprenderás

1. El árbol de decisión
2. Random Forest: el bosque que vota
3. Boosting: XGBoost y LightGBM

### Chuleta

- Un árbol: preguntas de sí o no, aprendidas
- Bosque: muchos árboles al azar que votan
- Boosting: cada árbol corrige al anterior

### Archivos

- [`es/models.ipynb`](es/models.ipynb)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Abre el notebook en VS Code con el kernel del proyecto (`uv add ipykernel`) o súbelo a Google Colab. Las salidas guardadas son las que se ven en el vídeo.

Paquetes que usa: `uv add lightgbm scikit-learn xgboost`

### Reto

> Entrena un árbol sin límite de profundidad para predecir la nota y compara su R² en entrenamiento y en test.

**Solución** (se ve al principio del episodio 5.7):

- [`reto/models.ipynb`](reto/models.ipynb)

*Cómo se resuelve:* el árbol sin límite, con su R² real en entrenamiento y en test.

## English

**5.6 · Trees and Forests**

### What you'll learn

1. Decision trees
2. Random forests: trees that vote
3. Boosting: XGBoost and LightGBM

### Cheat sheet

- A tree: yes-or-no questions it learns
- Forest: many random trees that vote
- Boosting: each tree fixes the last one

### Files

- [`en/models.ipynb`](en/models.ipynb)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Open the notebook in VS Code with the project's kernel (`uv add ipykernel`) or upload it to Google Colab. The saved outputs are the ones shown in the video.

Packages it uses: `uv add lightgbm scikit-learn xgboost`

### Challenge

> Train a decision tree with no depth limit to predict the rating, and compare its R² on the training set and on the test set.

**Solution** (shown at the start of episode 5.7):

- [`reto/models.ipynb`](reto/models.ipynb)
