# 3.1 · NumPy I: por qué es tan rápido / NumPy I: Why It's So Fast

[Castellano](#castellano) · [English](#english) · [← Python para datos / Python for Data](../README.md)

## Castellano

**3.1 · NumPy I: por qué es tan rápido**

### Qué aprenderás

1. Qué es un array y por qué no es una lista
2. dtype, shape y cómo crear arrays
3. Vectorizar: operar sin bucles

### Chuleta

- Array: mismo tipo, juntos y en fila
- dtype, shape y ndim lo describen
- Vectoriza: una orden para todo el array

### Archivos

- [`es/hours.py`](es/hours.py)
- [`es/pyproject.toml`](es/pyproject.toml)
- [`es/speed.py`](es/speed.py)
- [`es/speed_trap.py`](es/speed_trap.py)
- [`es/src/cinebot/cli.py`](es/src/cinebot/cli.py)
- [`es/src/cinebot/models.py`](es/src/cinebot/models.py)
- [`es/tests/test_collection.py`](es/tests/test_collection.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python speed.py
```

Paquetes que usa: `uv add numpy`

### Reto

> Genera con np.random.default_rng(42) un millón de duraciones enteras entre 80 y 180 minutos y calcula, sin bucles, la duración media en horas y cuántas horas ocuparían todas seguidas.

**Solución** (se ve al principio del episodio 3.2):

- [`reto/es/durations.py`](reto/es/durations.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el millón de duraciones, con su salida real.

## English

**3.1 · NumPy I: Why It's So Fast**

### What you'll learn

1. What an array is, and why it isn't a list
2. dtype, shape, and how to create arrays
3. Vectorizing: math without loops

### Cheat sheet

- Array: one type, packed in a row
- dtype, shape and ndim describe it
- Vectorize: one command, whole array

### Files

- [`en/hours.py`](en/hours.py)
- [`en/pyproject.toml`](en/pyproject.toml)
- [`en/speed.py`](en/speed.py)
- [`en/speed_trap.py`](en/speed_trap.py)
- [`en/src/cinebot/cli.py`](en/src/cinebot/cli.py)
- [`en/src/cinebot/models.py`](en/src/cinebot/models.py)
- [`en/tests/test_collection.py`](en/tests/test_collection.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python speed.py
```

Packages it uses: `uv add numpy`

### Challenge

> Use np.random.default_rng(42) to generate a million whole-number runtimes between 80 and 180 minutes, and work out, with no loops, the mean runtime in hours and how many hours they'd fill back to back.

**Solution** (shown at the start of episode 3.2):

- [`reto/en/durations.py`](reto/en/durations.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
