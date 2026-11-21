# 10.4 · Python rápido / Fast Python

[Castellano](#castellano) · [English](#english) · [← Experto: proyecto final / Expert: Final Project](../README.md)

## Castellano

**10.4 · Python rápido**

### Qué aprenderás

1. Perfilar con cProfile
2. Vectorizar, caché y async
3. Cuándo merece la pena Polars o Numba

### Chuleta

- Mide primero: lo lento es poco código
- Vectoriza, cachea y espera a la vez
- Polars y Numba, solo si la medida lo pide

### Archivos

- [`es/bench.py`](es/bench.py)
- [`es/card.py`](es/card.py)
- [`es/race.py`](es/race.py)
- [`es/slow.py`](es/slow.py)
- [`es/smooth.py`](es/smooth.py)
- [`es/src/cinebot/ml.py`](es/src/cinebot/ml.py)
- [`es/src/cinebot/tools.py`](es/src/cinebot/tools.py)
- [`es/tables.py`](es/tables.py)
- [`es/timing.py`](es/timing.py)
- [`es/wait.py`](es/wait.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python timing.py
```

Paquetes que usa: `uv add joblib numba numpy pandas polars scikit-learn`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

### Reto

> Haz que el asistente consulte dos herramientas a la vez con asyncio.gather y mide cuánto se ahorra.

**Solución** (se ve al principio del episodio 10.5):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `asyncio.gather` y el ahorro real.

## English

**10.4 · Fast Python**

### What you'll learn

1. Profiling with cProfile
2. Vectorizing, caching and async
3. When Polars or Numba pays off

### Cheat sheet

- Measure first: the slow part is small
- Vectorize, cache, and wait in parallel
- Polars and Numba only when measured

### Files

- [`en/bench.py`](en/bench.py)
- [`en/card.py`](en/card.py)
- [`en/race.py`](en/race.py)
- [`en/slow.py`](en/slow.py)
- [`en/smooth.py`](en/smooth.py)
- [`en/src/cinebot/ml.py`](en/src/cinebot/ml.py)
- [`en/src/cinebot/tools.py`](en/src/cinebot/tools.py)
- [`en/tables.py`](en/tables.py)
- [`en/timing.py`](en/timing.py)
- [`en/wait.py`](en/wait.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python timing.py
```

Packages it uses: `uv add joblib numba numpy pandas polars scikit-learn`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

### Challenge

> Make the assistant call two tools at the same time with asyncio.gather, and measure how much it saves.

**Solution** (shown at the start of episode 10.5):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
