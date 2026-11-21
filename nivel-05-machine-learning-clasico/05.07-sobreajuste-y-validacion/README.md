# 5.7 · Sobreajuste y validación / Overfitting and Validation

[Castellano](#castellano) · [English](#english) · [← Machine learning clásico / Classical Machine Learning](../README.md)

## Castellano

**5.7 · Sobreajuste y validación**

### Qué aprenderás

1. Sobreajuste e infraajuste
2. Validación cruzada
3. Buscar hiperparámetros

### Chuleta

- Memorizar no es aprender: mira el error en lo nuevo
- Elige con validación cruzada; el test, al final
- Las perillas se buscan, no se adivinan

### Archivos

- [`es/likes.ipynb`](es/likes.ipynb)
- [`es/models.ipynb`](es/models.ipynb)

### Cómo ejecutarlo

Abre el notebook en VS Code con el kernel del proyecto (`uv add ipykernel`) o súbelo a Google Colab. Las salidas guardadas son las que se ven en el vídeo.

Paquetes que usa: `uv add scikit-learn`

### Reto

> Usa GridSearchCV para elegir el n_neighbors del kNN del 5.4 entre 1 y 30.

**Solución** (se ve al principio del episodio 5.8):

- [`reto/likes.ipynb`](reto/likes.ipynb)

*Cómo se resuelve:* el mejor `k` con `GridSearchCV`, con su puntuación real, y el aviso del escalador.

## English

**5.7 · Overfitting and Validation**

### What you'll learn

1. Overfitting and underfitting
2. Cross-validation
3. Tuning hyperparameters

### Cheat sheet

- Memorizing isn't learning: check new data
- Choose with cross-validation; test at the end
- Search for the knob settings, don't guess

### Files

- [`en/likes.ipynb`](en/likes.ipynb)
- [`en/models.ipynb`](en/models.ipynb)

### How to run it

Open the notebook in VS Code with the project's kernel (`uv add ipykernel`) or upload it to Google Colab. The saved outputs are the ones shown in the video.

Packages it uses: `uv add scikit-learn`

### Challenge

> Use GridSearchCV to pick the n_neighbors of your kNN from 5.4, between 1 and 30.

**Solution** (shown at the start of episode 5.8):

- [`reto/likes.ipynb`](reto/likes.ipynb)
