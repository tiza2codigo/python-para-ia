# 5.9 · Aprendizaje no supervisado / Unsupervised Learning

[Castellano](#castellano) · [English](#english) · [← Machine learning clásico / Classical Machine Learning](../README.md)

## Castellano

**5.9 · Aprendizaje no supervisado**

### Qué aprenderás

1. K-Means: agrupar sin etiquetas
2. PCA: muchas columnas en un mapa
3. Visualizar los grupos

### Chuleta

- K-Means: banderas, acercar, mover y repetir
- El codo orienta para elegir k
- PCA: la mejor foto; los nombres, tuyos

### Archivos

- [`es/clusters.ipynb`](es/clusters.ipynb)
- [`es/predict_rating.py`](es/predict_rating.py)
- [`es/train_rating.py`](es/train_rating.py)

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python train_rating.py
```
Abre el notebook en VS Code con el kernel del proyecto (`uv add ipykernel`) o súbelo a Google Colab. Las salidas guardadas son las que se ven en el vídeo.

Paquetes que usa: `uv add joblib matplotlib numpy pandas scikit-learn`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

### Reto

> ¿Qué género predomina en cada grupo? Usa pd.crosstab con la columna cluster y la columna genre.

**Solución** (se ve al principio del episodio 5.10):

- [`reto/es/clusters.ipynb`](reto/es/clusters.ipynb)

*Cómo se resuelve:* el `crosstab` de grupos y géneros, con la salida real.

## English

**5.9 · Unsupervised Learning**

### What you'll learn

1. K-Means: grouping without labels
2. PCA: many columns on one map
3. Visualizing the clusters

### Cheat sheet

- K-Means: flags, assign, move, repeat
- The elbow is a hint for choosing k
- PCA: the best photo; the names are yours

### Files

- [`en/clusters.ipynb`](en/clusters.ipynb)
- [`en/predict_rating.py`](en/predict_rating.py)
- [`en/train_rating.py`](en/train_rating.py)

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python train_rating.py
```
Open the notebook in VS Code with the project's kernel (`uv add ipykernel`) or upload it to Google Colab. The saved outputs are the ones shown in the video.

Packages it uses: `uv add joblib matplotlib numpy pandas scikit-learn`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

### Challenge

> Which genre dominates each cluster? Use pd.crosstab with the cluster column and the genre column.

**Solution** (shown at the start of episode 5.10):

- [`reto/en/clusters.ipynb`](reto/en/clusters.ipynb)
