# 4.1 · Vectores y matrices con intuición / Vectors and Matrices, Intuitively

[Castellano](#castellano) · [English](#english) · [← Matemáticas para IA / Math for AI](../README.md)

## Castellano

**4.1 · Vectores y matrices con intuición**

### Qué aprenderás

1. Qué es un vector: flecha y lista de rasgos
2. Sumar y multiplicar por un número
3. Matrices y multiplicación de matrices

### Chuleta

- Vector: una flecha y una lista de rasgos
- Sumar: punta con cola. Por un número: estirar o encoger
- Filas × columnas: (m, n) @ (n, p) → (m, p)

### Archivos

- [`es/norm.py`](es/norm.py)
- [`es/tastes.py`](es/tastes.py)
- [`es/tastes_error.py`](es/tastes_error.py)
- [`es/top_vectors.py`](es/top_vectors.py)
- [`es/vectors.py`](es/vectors.py)
- [`es/vectors_1.py`](es/vectors_1.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python top_vectors.py
```

Paquetes que usa: `uv add numpy pandas`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

### Reto

> Calcula la longitud del vector de gustos de Leo con Pitágoras, sin usar np.linalg, y compárala con np.linalg.norm.

**Solución** (se ve al principio del episodio 4.2):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* la norma de los gustos de Leo por Pitágoras y con `np.linalg.norm`, con la salida real.

## English

**4.1 · Vectors and Matrices, Intuitively**

### What you'll learn

1. What a vector is: arrow and list of traits
2. Adding and scaling vectors by a number
3. Matrices and matrix multiplication

### Cheat sheet

- A vector: an arrow and a list of traits
- Adding: tip to tail. Times a number: stretch or shrink
- Rows × columns: (m, n) @ (n, p) → (m, p)

### Files

- [`en/norm.py`](en/norm.py)
- [`en/tastes.py`](en/tastes.py)
- [`en/tastes_error.py`](en/tastes_error.py)
- [`en/top_vectors.py`](en/top_vectors.py)
- [`en/vectors.py`](en/vectors.py)
- [`en/vectors_1.py`](en/vectors_1.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python top_vectors.py
```

Packages it uses: `uv add numpy pandas`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

### Challenge

> Find the length of Leo's taste vector with Pythagoras, without np.linalg, and compare it with np.linalg.norm.

**Solution** (shown at the start of episode 4.2):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
