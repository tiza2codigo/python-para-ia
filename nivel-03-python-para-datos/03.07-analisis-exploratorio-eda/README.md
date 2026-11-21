# 3.7 · Análisis exploratorio (EDA) / Exploratory Data Analysis (EDA)

[Castellano](#castellano) · [English](#english) · [← Python para datos / Python for Data](../README.md)

## Castellano

**3.7 · Análisis exploratorio (EDA)**

### Qué aprenderás

1. Un método para explorar datos
2. Distribuciones y valores atípicos
3. Correlaciones, y qué no son

### Chuleta

- EDA: primero preguntas, luego pistas
- Cola larga: logaritmo, mediana e IQR
- Correlación: solo rectas, y no es causa

### Archivos

- [`es/eda.ipynb`](es/eda.ipynb)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Abre el notebook en VS Code con el kernel del proyecto (`uv add ipykernel`) o súbelo a Google Colab. Las salidas guardadas son las que se ven en el vídeo.

Paquetes que usa: `uv add matplotlib numpy pandas polars seaborn`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

### Reto

> ¿Qué país hace las películas mejor valoradas, contando solo los países con al menos 100 películas?

**Solución** (se ve al principio del episodio 3.8):

- [`reto/es/eda.ipynb`](reto/es/eda.ipynb)

*Cómo se resuelve:* el país mejor valorado con al menos 100 películas, con su salida real. Se convierte en la cuarta pregunta del informe.

## English

**3.7 · Exploratory Data Analysis (EDA)**

### What you'll learn

1. A method for exploring data
2. Distributions and outliers
3. Correlations, and what they aren't

### Cheat sheet

- EDA: questions first, then clues
- Long tail: log scale, median, IQR
- Correlation: straight lines, not causes

### Files

- [`en/eda.ipynb`](en/eda.ipynb)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Open the notebook in VS Code with the project's kernel (`uv add ipykernel`) or upload it to Google Colab. The saved outputs are the ones shown in the video.

Packages it uses: `uv add matplotlib numpy pandas polars seaborn`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

### Challenge

> Which country makes the best-rated movies, counting only countries with at least 100 movies?

**Solution** (shown at the start of episode 3.8):

- [`reto/en/eda.ipynb`](reto/en/eda.ipynb)
