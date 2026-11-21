# 3.3 · pandas I: una hoja de cálculo con superpoderes / pandas I: A Spreadsheet with Superpowers

[Castellano](#castellano) · [English](#english) · [← Python para datos / Python for Data](../README.md)

## Castellano

**3.3 · pandas I: una hoja de cálculo con superpoderes**

### Qué aprenderás

1. Series y DataFrame
2. Cargar un CSV con read_csv
3. Mirar los datos: head, info y describe

### Chuleta

- DataFrame: una tabla; cada columna, una Series
- pd.read_csv carga un CSV en un DataFrame
- Datos nuevos: shape, head, info y describe

### Archivos

- [`es/catalog.ipynb`](es/catalog.ipynb)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Abre el notebook en VS Code con el kernel del proyecto (`uv add ipykernel`) o súbelo a Google Colab. Las salidas guardadas son las que se ven en el vídeo.

Paquetes que usa: `uv add pandas`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

### Reto

> Carga reviews.csv y responde: cuántas reseñas hay, cuántos usuarios distintos y cuál es la puntuación más frecuente.

**Solución** (se ve al principio del episodio 3.4):

- [`reto/explore.ipynb`](reto/explore.ipynb)

*Cómo se resuelve:* las tres respuestas sobre `reviews.csv`, con su salida real.

## English

**3.3 · pandas I: A Spreadsheet with Superpowers**

### What you'll learn

1. Series and DataFrames
2. Loading a CSV with read_csv
3. Looking at data: head, info and describe

### Cheat sheet

- DataFrame: a table; each column, a Series
- pd.read_csv loads a CSV into a DataFrame
- New data: shape, head, info and describe

### Files

- [`en/catalog.ipynb`](en/catalog.ipynb)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Open the notebook in VS Code with the project's kernel (`uv add ipykernel`) or upload it to Google Colab. The saved outputs are the ones shown in the video.

Packages it uses: `uv add pandas`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

### Challenge

> Load reviews.csv and answer: how many reviews there are, how many different users, and which star rating is the most common.

**Solution** (shown at the start of episode 3.4):

- [`reto/explore.ipynb`](reto/explore.ipynb)
