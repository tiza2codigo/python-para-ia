# 5.5 · Métricas / Metrics

[Castellano](#castellano) · [English](#english) · [← Machine learning clásico / Classical Machine Learning](../README.md)

## Castellano

**5.5 · Métricas**

### Qué aprenderás

1. La trampa de la accuracy
2. Matriz de confusión, precisión, recall y F1
3. Elegir la métrica según lo que cuesta cada error

### Chuleta

- La accuracy sola engaña: compárala con el listón
- Precisión: ¿acerté al decir sí? Recall: ¿las encontré?
- El umbral y la métrica, según qué error duele más

### Archivos

- [`metrics.ipynb`](metrics.ipynb)

### Cómo ejecutarlo

Abre el notebook en VS Code con el kernel del proyecto (`uv add ipykernel`) o súbelo a Google Colab. Las salidas guardadas son las que se ven en el vídeo.

Paquetes que usa: `uv add numpy scikit-learn`

### Reto

> Recorre los umbrales de 0,1 a 0,9 y elige el más bajo con el que la precisión llega a 0,8, para que a Leo casi nunca le recomienden una película mala.

**Solución** (se ve al principio del episodio 5.6):

- [`reto/models.ipynb`](reto/models.ipynb)

*Cómo se resuelve:* la tabla de umbrales y el elegido, con valores reales.

## English

**5.5 · Metrics**

### What you'll learn

1. The accuracy trap
2. Confusion matrix, precision, recall and F1
3. Choosing the metric by what each error costs

### Cheat sheet

- Accuracy alone can lie: compare it to the baseline
- Precision: was I right? Recall: did I find them?
- Pick threshold and metric by which error hurts more

### Files

- [`metrics.ipynb`](metrics.ipynb)

### How to run it

Open the notebook in VS Code with the project's kernel (`uv add ipykernel`) or upload it to Google Colab. The saved outputs are the ones shown in the video.

Packages it uses: `uv add numpy scikit-learn`

### Challenge

> Loop over the thresholds from 0.1 to 0.9 and pick the lowest one where precision reaches 0.8, so Leo almost never gets recommended a bad movie.

**Solution** (shown at the start of episode 5.6):

- [`reto/models.ipynb`](reto/models.ipynb)
