# 2.10 · Código profesional / Professional Code

[Castellano](#castellano) · [English](#english) · [← Python intermedio / Intermediate Python](../README.md)

## Castellano

**2.10 · Código profesional**

### Qué aprenderás

1. Estilo PEP 8 y ruff
2. Comprobar tipos con mypy
3. Tests con pytest

### Chuleta

- PEP 8 es el estilo; ruff lo revisa y lo aplica
- mypy lee los type hints y avisa antes de ejecutar
- Tests: funciones test_ con assert; pytest las pasa

### Archivos

- [`es/main.py`](es/main.py)
- [`es/pyproject.toml`](es/pyproject.toml)
- [`es/src/cinebot/models.py`](es/src/cinebot/models.py)
- [`es/src/cinebot/stats.py`](es/src/cinebot/stats.py)
- [`es/stats_antes.py`](es/stats_antes.py)
- [`es/stats_despues.py`](es/stats_despues.py)
- [`es/tests/test_movie.py`](es/tests/test_movie.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python stats_antes.py
```

Paquetes que usa: `uv add pytest`

### Reto

> Escribe tests para Collection.best(n): con la colección vacía, con n mayor que el número de películas y el caso normal.

**Solución** (se ve al principio del episodio 2.11):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* los tres tests de `best`, en verde.

## English

**2.10 · Professional Code**

### What you'll learn

1. PEP 8 style and ruff
2. Type checking with mypy
3. Testing with pytest

### Cheat sheet

- PEP 8 is the style; ruff enforces it
- mypy reads your type hints and warns before you run
- Tests: test_ functions with assert; pytest runs them

### Files

- [`en/main.py`](en/main.py)
- [`en/pyproject.toml`](en/pyproject.toml)
- [`en/src/cinebot/models.py`](en/src/cinebot/models.py)
- [`en/src/cinebot/stats.py`](en/src/cinebot/stats.py)
- [`en/stats_after.py`](en/stats_after.py)
- [`en/stats_before.py`](en/stats_before.py)
- [`en/tests/test_movie.py`](en/tests/test_movie.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python stats_before.py
```

Packages it uses: `uv add pytest`

### Challenge

> Write tests for Collection.best(n): with an empty collection, with n bigger than the number of movies, and the normal case.

**Solution** (shown at the start of episode 2.11):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
