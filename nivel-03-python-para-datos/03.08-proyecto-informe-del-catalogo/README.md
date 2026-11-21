# 3.8 · Proyecto: informe del catálogo / Project: Catalog Report

[Castellano](#castellano) · [English](#english) · [← Python para datos / Python for Data](../README.md)

## Castellano

**3.8 · Proyecto: informe del catálogo**

### Qué aprenderás

1. Estructurar un notebook de análisis
2. Cuatro preguntas, gráficos y conclusiones
3. Presentar resultados a quien no programa

### Chuleta

- Cargar y limpiar, antes que nada
- Resumir y agrupar para responder
- Contar con gráficos: un mensaje cada uno

### Archivos

- [`es/report.ipynb`](es/report.ipynb)
- [`es/src/cinebot/data.py`](es/src/cinebot/data.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python src/cinebot/data.py
```
Abre el notebook en VS Code con el kernel del proyecto (`uv add ipykernel`) o súbelo a Google Colab. Las salidas guardadas son las que se ven en el vídeo.

Paquetes que usa: `uv add matplotlib pandas seaborn`

### Reto

> Convierte las 5 películas más votadas en vectores de 3 números con NumPy (nota, duración y año), escalados de 0 a 1 con min-max.

**Solución** (se ve al principio del episodio 4.1):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:*

- las 5 películas más votadas del catálogo como vectores de 3 números escalados de 0 a 1.
- `nlargest(5, "votes")[["rating", "duration_min", "year"]].to_numpy()` y el min-max por columnas del 3.2.
- Enseña la salida real. Ana: «acabas de convertir películas en vectores; hoy veremos qué significa eso».

## English

**3.8 · Project: Catalog Report**

### What you'll learn

1. Structure an analysis notebook
2. Four questions, charts and takeaways
3. Present results to non-programmers

### Cheat sheet

- Load and clean, before anything else
- Summarize and group to get answers
- Tell it with charts: one message each

### Files

- [`en/report.ipynb`](en/report.ipynb)
- [`en/src/cinebot/data.py`](en/src/cinebot/data.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python src/cinebot/data.py
```
Open the notebook in VS Code with the project's kernel (`uv add ipykernel`) or upload it to Google Colab. The saved outputs are the ones shown in the video.

Packages it uses: `uv add matplotlib pandas seaborn`

### Challenge

> Turn the 5 most-voted movies into vectors of 3 numbers with NumPy (rating, length and year), scaled from 0 to 1 with min-max.

**Solution** (shown at the start of episode 4.1):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
