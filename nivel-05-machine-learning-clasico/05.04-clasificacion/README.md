# 5.4 · Clasificación / Classification

[Castellano](#castellano) · [English](#english) · [← Machine learning clásico / Classical Machine Learning](../README.md)

## Castellano

**5.4 · Clasificación**

### Qué aprenderás

1. Regresión logística: la curva en S
2. k vecinos más cercanos (kNN)
3. Probabilidad frente a decisión: el umbral

### Chuleta

- Logística: recta + sigmoide = probabilidad
- kNN: votan los k vecinos; escala antes
- El umbral convierte probabilidad en decisión

### Archivos

- [`es/classify.ipynb`](es/classify.ipynb)

### Cómo ejecutarlo

Abre el notebook en VS Code con el kernel del proyecto (`uv add ipykernel`) o súbelo a Google Colab. Las salidas guardadas son las que se ven en el vídeo.

Paquetes que usa: `uv add pandas scikit-learn`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

### Reto

> Cambia el umbral de decisión a 0,7 con predict_proba y cuenta cuántas películas del test recomendarías ahora.

**Solución** (se ve al principio del episodio 5.5):

- [`reto/metrics.ipynb`](reto/metrics.ipynb)

*Cómo se resuelve:* el umbral de 0,7 y cuántas recomendaciones quedan, con valores reales.

## English

**5.4 · Classification**

### What you'll learn

1. Logistic regression: the S-curve
2. k-nearest neighbors (kNN)
3. Probability vs. decision: the threshold

### Cheat sheet

- Logistic: line + sigmoid = probability
- kNN: the k neighbors vote; scale first
- The threshold turns probability into a decision

### Files

- [`en/classify.ipynb`](en/classify.ipynb)

### How to run it

Open the notebook in VS Code with the project's kernel (`uv add ipykernel`) or upload it to Google Colab. The saved outputs are the ones shown in the video.

Packages it uses: `uv add pandas scikit-learn`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

### Challenge

> Change the decision threshold to 0.7 using predict_proba, and count how many test movies you'd recommend now.

**Solution** (shown at the start of episode 5.5):

- [`reto/metrics.ipynb`](reto/metrics.ipynb)
