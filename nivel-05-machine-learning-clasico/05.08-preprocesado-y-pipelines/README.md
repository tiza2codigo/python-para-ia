# 5.8 · Preprocesado y pipelines / Preprocessing and Pipelines

[Castellano](#castellano) · [English](#english) · [← Machine learning clásico / Classical Machine Learning](../README.md)

## Castellano

**5.8 · Preprocesado y pipelines**

### Qué aprenderás

1. Escalar, one-hot e imputar nulos
2. ColumnTransformer y Pipeline
3. La fuga de datos

### Chuleta

- Escala, codifica en one-hot y rellena con la mediana
- Pipeline: prepara y entrena como una sola pieza
- Fuga: nada del examen al entrenar

### Archivos

- [`es/likes.ipynb`](es/likes.ipynb)
- [`es/pipeline.ipynb`](es/pipeline.ipynb)

### Cómo ejecutarlo

Abre el notebook en VS Code con el kernel del proyecto (`uv add ipykernel`) o súbelo a Google Colab. Las salidas guardadas son las que se ven en el vídeo.

Paquetes que usa: `uv add numpy pandas scikit-learn`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

### Reto

> Guarda tu pipeline con joblib.dump y cárgalo en otro script para predecir la nota de una película nueva inventada.

**Solución** (se ve al principio del episodio 5.9):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el pipeline guardado y cargado, con la predicción real para la película inventada.

## English

**5.8 · Preprocessing and Pipelines**

### What you'll learn

1. Scaling, one-hot and imputing nulls
2. ColumnTransformer and Pipeline
3. Data leakage

### Cheat sheet

- Scale, one-hot encode, fill with the median
- Pipeline: prepare and train as one piece
- Leakage: nothing from the test in training

### Files

- [`en/likes.ipynb`](en/likes.ipynb)
- [`en/pipeline.ipynb`](en/pipeline.ipynb)

### How to run it

Open the notebook in VS Code with the project's kernel (`uv add ipykernel`) or upload it to Google Colab. The saved outputs are the ones shown in the video.

Packages it uses: `uv add numpy pandas scikit-learn`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

### Challenge

> Save your pipeline with joblib.dump and load it in another script to predict the rating of a new, made-up movie.

**Solution** (shown at the start of episode 5.9):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
