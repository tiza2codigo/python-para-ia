# 3.2 · NumPy II / NumPy II

[Castellano](#castellano) · [English](#english) · [← Python para datos / Python for Data](../README.md)

## Castellano

**3.2 · NumPy II**

### Qué aprenderás

1. Indexar y recortar arrays en 1D y 2D
2. Filtrar con máscaras booleanas
3. Broadcasting y estadísticas por ejes

### Chuleta

- a[fila, columna]: a[3, 0], a[:, 1] y a[1:3]
- Máscara: r[r > 7]; & y | con paréntesis
- Formas por la derecha; axis=0 ↓, axis=1 →

### Archivos

- [`es/critics.py`](es/critics.py)
- [`es/critics_error_directo.py`](es/critics_error_directo.py)
- [`es/exercise.py`](es/exercise.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python critics.py
```

Paquetes que usa: `uv add numpy`

### Reto

> Con la matriz de películas por críticos, encuentra con NumPy qué película tiene la mejor nota media y qué crítico es el más duro.

**Solución** (se ve al principio del episodio 3.3):

- [`reto/es/best.py`](reto/es/best.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* la mejor película y el crítico más duro, con `argmax` y `argmin`.

## English

**3.2 · NumPy II**

### What you'll learn

1. Indexing and slicing 1D and 2D arrays
2. Filtering with boolean masks
3. Broadcasting and stats along axes

### Cheat sheet

- a[row, column]: a[3, 0], a[:, 1] and a[1:3]
- Masks: r[r > 7]; & and | with parentheses
- Shapes from the right; axis=0 ↓, axis=1 →

### Files

- [`en/critics.py`](en/critics.py)
- [`en/critics_error_directo.py`](en/critics_error_directo.py)
- [`en/exercise.py`](en/exercise.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python critics.py
```

Packages it uses: `uv add numpy`

### Challenge

> Using the movies-by-critics matrix, find with NumPy which movie has the best average rating and which critic is the harshest.

**Solution** (shown at the start of episode 3.3):

- [`reto/en/best.py`](reto/en/best.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
