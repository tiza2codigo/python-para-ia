# 2.3 · Archivos / Files

[Castellano](#castellano) · [English](#english) · [← Python intermedio / Intermediate Python](../README.md)

## Castellano

**2.3 · Archivos**

### Qué aprenderás

1. Rutas con pathlib
2. Leer y escribir texto con with
3. Guardar datos en CSV y JSON

### Chuleta

- Path une rutas con / y sabe si existen
- with open cierra solo; "w" borra y "a" añade
- CSV para tablas; JSON para datos anidados

### Archivos

- [`es/average_csv.py`](es/average_csv.py)
- [`es/load_movies.py`](es/load_movies.py)
- [`es/modes.py`](es/modes.py)
- [`es/movies.csv`](es/movies.csv)
- [`es/movies.json`](es/movies.json)
- [`es/note.py`](es/note.py)
- [`es/paths.py`](es/paths.py)
- [`es/save_movies.py`](es/save_movies.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python paths.py
```

### Reto

> Programa que añada cada película que escribas a watchlist.txt, una por línea, y que al empezar muestre las que ya había.

**Solución** (se ve al principio del episodio 2.4):

- [`reto/es/watchlist.py`](reto/es/watchlist.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el `watchlist.txt` persistente, con dos ejecuciones seguidas en las que la segunda recuerda la primera.

## English

**2.3 · Files**

### What you'll learn

1. Paths with pathlib
2. Reading and writing text with with
3. Saving data as CSV and JSON

### Cheat sheet

- Path joins paths with / and knows if they exist
- with open closes by itself; "w" wipes, "a" appends
- CSV for tables; JSON for nested data

### Files

- [`en/average_csv.py`](en/average_csv.py)
- [`en/load_movies.py`](en/load_movies.py)
- [`en/modes.py`](en/modes.py)
- [`en/movies.csv`](en/movies.csv)
- [`en/movies.json`](en/movies.json)
- [`en/note.py`](en/note.py)
- [`en/paths.py`](en/paths.py)
- [`en/save_movies.py`](en/save_movies.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python paths.py
```

### Challenge

> Write a program that adds each movie you type to watchlist.txt, one per line, and that shows the ones already saved when it starts.

**Solution** (shown at the start of episode 2.4):

- [`reto/en/watchlist.py`](reto/en/watchlist.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
