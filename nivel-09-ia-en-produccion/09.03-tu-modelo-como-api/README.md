# 9.3 · Tu modelo como API / Your Model as an API

[Castellano](#castellano) · [English](#english) · [← IA en producción / AI in Production](../README.md)

## Castellano

**9.3 · Tu modelo como API**

### Qué aprenderás

1. FastAPI y sus rutas
2. Validación con Pydantic
3. Documentación automática

### Chuleta

- Una función por ruta, con su decorador
- Pydantic valida y documenta la API
- El modelo se carga una vez, en el lifespan

### Archivos

- [`es/api.py`](es/api.py)
- [`es/bench.py`](es/bench.py)
- [`es/src/cinebot/api.py`](es/src/cinebot/api.py)
- [`es/src/cinebot/ml.py`](es/src/cinebot/ml.py)
- [`es/tests/test_api.py`](es/tests/test_api.py)
- [`es/try_api.py`](es/try_api.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python try_api.py
```

Paquetes que usa: `uv add fastapi httpx joblib numpy pandas pydantic pytest scikit-learn`

### Reto

> Añade una ruta GET /movies?genre=...&min_rating=... que filtre el catálogo y devuelva como mucho 10 películas.

**Solución** (se ve al principio del episodio 9.4):

- [`reto/es/fragmentos.md`](reto/es/fragmentos.md) · trozos de código que solo se ven en parte
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* la ruta con filtros, con su respuesta real.

## English

**9.3 · Your Model as an API**

### What you'll learn

1. FastAPI and its routes
2. Validation with Pydantic
3. Automatic documentation

### Cheat sheet

- One function per route, with its decorator
- Pydantic validates and documents the API
- Load the model once, in the lifespan

### Files

- [`en/api.py`](en/api.py)
- [`en/bench.py`](en/bench.py)
- [`en/src/cinebot/api.py`](en/src/cinebot/api.py)
- [`en/src/cinebot/ml.py`](en/src/cinebot/ml.py)
- [`en/tests/test_api.py`](en/tests/test_api.py)
- [`en/try_api.py`](en/try_api.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python try_api.py
```

Packages it uses: `uv add fastapi httpx joblib numpy pandas pydantic pytest scikit-learn`

### Challenge

> Add a route GET /movies?genre=...&min_rating=... that filters the catalog and returns at most 10 movies.

**Solution** (shown at the start of episode 9.4):

- [`reto/en/fragments.md`](reto/en/fragments.md) · code that is only partly shown
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
