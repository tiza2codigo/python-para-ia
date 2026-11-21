# 2.7 · Iteradores y generadores / Iterators and Generators

[Castellano](#castellano) · [English](#english) · [← Python intermedio / Intermediate Python](../README.md)

## Castellano

**2.7 · Iteradores y generadores**

### Qué aprenderás

1. Qué hace un for por dentro: iter y next
2. Generadores con yield
3. Datos enormes sin llenar la memoria

### Chuleta

- El for pide next hasta el StopIteration
- yield pausa la función: un grifo, no un cubo
- Generador: datos enormes, poca memoria

### Archivos

- [`es/batches.py`](es/batches.py)
- [`es/big_movies.csv`](es/big_movies.csv)
- [`es/for_while.py`](es/for_while.py)
- [`es/gen_demo.py`](es/gen_demo.py)
- [`es/inside_for.py`](es/inside_for.py)
- [`es/make_csv.py`](es/make_csv.py)
- [`es/memory.py`](es/memory.py)
- [`es/reader.py`](es/reader.py)
- [`es/total.py`](es/total.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python memory.py
```

### Reto

> Escribe un generador clean_lines(path) que devuelva solo las líneas no vacías de un archivo, sin espacios a los lados.

**Solución** (se ve al principio del episodio 2.8):

- [`reto/es/clean.py`](reto/es/clean.py)
- [`reto/es/watchlist.txt`](reto/es/watchlist.txt)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `clean_lines`, ejecutado sobre un archivo con líneas en blanco.

## English

**2.7 · Iterators and Generators**

### What you'll learn

1. What a for loop does inside: iter and next
2. Generators with yield
3. Huge data without filling up memory

### Cheat sheet

- A for loop calls next until StopIteration
- yield pauses: a faucet, not a bucket
- Generators: huge data, tiny memory

### Files

- [`en/batches.py`](en/batches.py)
- [`en/big_movies.csv`](en/big_movies.csv)
- [`en/for_while.py`](en/for_while.py)
- [`en/gen_demo.py`](en/gen_demo.py)
- [`en/inside_for.py`](en/inside_for.py)
- [`en/make_csv.py`](en/make_csv.py)
- [`en/memory.py`](en/memory.py)
- [`en/reader.py`](en/reader.py)
- [`en/total.py`](en/total.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python memory.py
```

### Challenge

> Write a generator clean_lines(path) that yields only the non-empty lines of a file, with the spaces on both ends stripped off.

**Solution** (shown at the start of episode 2.8):

- [`reto/en/clean.py`](reto/en/clean.py)
- [`reto/en/watchlist.txt`](reto/en/watchlist.txt)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
