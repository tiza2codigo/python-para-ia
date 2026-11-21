# 7.1 · Del texto a los números / From Text to Numbers

[Castellano](#castellano) · [English](#english) · [← NLP y Transformers / NLP and Transformers](../README.md)

## Castellano

**7.1 · Del texto a los números**

### Qué aprenderás

1. Limpiar y tokenizar texto
2. La bolsa de palabras
3. TF-IDF: qué palabras importan

### Chuleta

- Tokenizar y contar: la bolsa de palabras
- TF-IDF: mucho aquí y poco en las demás
- Cuenta palabras: ni orden ni sinónimos

### Archivos

- [`es/reviews.ipynb`](es/reviews.ipynb)

### Cómo ejecutarlo

Abre el notebook en VS Code con el kernel del proyecto (`uv add ipykernel`) o súbelo a Google Colab. Las salidas guardadas son las que se ven en el vídeo.

Paquetes que usa: `uv add pandas scikit-learn`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

### Reto

> Prueba tu clasificador con «no me gustó nada» y «no está nada mal», y explica por qué acierta o falla.

**Solución** (se ve al principio del episodio 7.2):

- [`reto/es/reviews.ipynb`](reto/es/reviews.ipynb)

*Cómo se resuelve:* las negaciones, con unigramas y con bigramas, con las predicciones reales.

## English

**7.1 · From Text to Numbers**

### What you'll learn

1. Cleaning and tokenizing text
2. The bag of words
3. TF-IDF: which words matter

### Cheat sheet

- Tokenize and count: the bag of words
- TF-IDF: common here, rare elsewhere
- It counts words: no order, no synonyms

### Files

- [`en/reviews.ipynb`](en/reviews.ipynb)

### How to run it

Open the notebook in VS Code with the project's kernel (`uv add ipykernel`) or upload it to Google Colab. The saved outputs are the ones shown in the video.

Packages it uses: `uv add pandas scikit-learn`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

### Challenge

> Test your classifier on “I didn't like it at all” and “not bad at all,” and explain why it gets them right or wrong.

**Solution** (shown at the start of episode 7.2):

- [`reto/en/reviews.ipynb`](reto/en/reviews.ipynb)
