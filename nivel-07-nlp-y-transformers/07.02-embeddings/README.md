# 7.2 · Embeddings / Embeddings

[Castellano](#castellano) · [English](#english) · [← NLP y Transformers / NLP and Transformers](../README.md)

## Castellano

**7.2 · Embeddings**

### Qué aprenderás

1. Palabras como puntos en un mapa
2. rey − hombre + mujer ≈ reina
3. Embeddings de frases

### Chuleta

- Un embedding es un punto: cerca quiere decir parecido
- Las direcciones tienen sentido, como hombre → mujer
- Una frase, un vector; se comparan con el coseno

### Archivos

- [`es/embeddings.ipynb`](es/embeddings.ipynb)

### Cómo ejecutarlo

Los notebooks están pensados para Google Colab con GPU (Archivo → Subir notebook; Entorno de ejecución → Cambiar tipo → GPU). También funcionan en local, más despacio.

Paquetes que usa: `uv add gensim pandas scikit-learn sentence-transformers`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

### Reto

> Calcula el coseno entre los embeddings de «me encantó» y «lo odié», y entre «me encantó» y «me gustó mucho».

**Solución** (se ve al principio del episodio 7.3):

- [`reto/es/cosines.py`](reto/es/cosines.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* los dos cosenos reales y su lectura.

## English

**7.2 · Embeddings**

### What you'll learn

1. Words as points on a map
2. king − man + woman ≈ queen
3. Sentence embeddings

### Cheat sheet

- An embedding is a point: close means similar
- Directions carry meaning, like man → woman
- One sentence, one vector, compared with cosine

### Files

- [`en/embeddings.ipynb`](en/embeddings.ipynb)

### How to run it

The notebooks are meant for Google Colab with a GPU (File → Upload notebook; Runtime → Change runtime type → GPU). They also run locally, just slower.

Packages it uses: `uv add gensim pandas scikit-learn sentence-transformers`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

### Challenge

> Compute the cosine between the embeddings of “I loved it” and “I hated it,” and between “I loved it” and “I really liked it.”

**Solution** (shown at the start of episode 7.3):

- [`reto/en/cosines.py`](reto/en/cosines.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
