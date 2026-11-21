# 9.7 · Tests e integración continua / Tests and Continuous Integration

[Castellano](#castellano) · [English](#english) · [← IA en producción / AI in Production](../README.md)

## Castellano

**9.7 · Tests e integración continua**

### Qué aprenderás

1. GitHub Actions
2. Ruff y los tests en cada push
3. A main, solo lo que está en verde

### Chuleta

- Una API y una web sobre el modelo
- Docker lo empaqueta todo
- Probar y desplegar en automático

### Archivos

- [`es/.env.example`](es/.env.example)
- [`es/.github/workflows/ci.yml`](es/.github/workflows/ci.yml)
- [`es/.gitignore`](es/.gitignore)
- [`es/pyproject.toml`](es/pyproject.toml)
- [`es/src/cinebot/api.py`](es/src/cinebot/api.py)
- [`es/src/cinebot/light.py`](es/src/cinebot/light.py)
- [`es/src/cinebot/stats.py`](es/src/cinebot/stats.py)
- [`es/tests/test_api.py`](es/tests/test_api.py)
- [`es/tests/test_stats.py`](es/tests/test_stats.py)
- [`es/try_genres.py`](es/try_genres.py)
- [`es/README.md`](es/README.md)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python try_genres.py
```

Paquetes que usa: `uv add fastapi httpx pydantic pytest`

Los carteles están en [`datos/carteles/`](../../datos/carteles).

### Reto

> Dibuja en papel la arquitectura completa de CineBot, con todas sus piezas y por dónde viajan los datos.

La solución se ve al principio del episodio 10.1.

*Cómo se resuelve:*

- el diagrama de arquitectura de Ana y Leo, dibujado en la pizarra pieza a pieza:
- los datos (catálogo, reseñas y carteles);
- los modelos: nota, recomendador, gustos, carteles y sentimiento;
- el LLM con RAG y herramientas;
- la API, la web, Docker y la CI.

## English

**9.7 · Tests and Continuous Integration**

### What you'll learn

1. GitHub Actions
2. Ruff and the tests on every push
3. Only green changes reach main

### Cheat sheet

- An API and a website on the model
- Docker packages everything
- Test and deploy automatically

### Files

- [`en/.env.example`](en/.env.example)
- [`en/.github/workflows/ci.yml`](en/.github/workflows/ci.yml)
- [`en/.gitignore`](en/.gitignore)
- [`en/pyproject.toml`](en/pyproject.toml)
- [`en/src/cinebot/api.py`](en/src/cinebot/api.py)
- [`en/src/cinebot/light.py`](en/src/cinebot/light.py)
- [`en/src/cinebot/stats.py`](en/src/cinebot/stats.py)
- [`en/tests/test_api.py`](en/tests/test_api.py)
- [`en/tests/test_stats.py`](en/tests/test_stats.py)
- [`en/try_genres.py`](en/try_genres.py)
- [`en/README.md`](en/README.md)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python try_genres.py
```

Packages it uses: `uv add fastapi httpx pydantic pytest`

The posters are in [`datos/carteles/`](../../datos/carteles).

### Challenge

> Draw CineBot's complete architecture on paper, with all its pieces and the paths the data travels.

The solution is shown at the start of episode 10.1.
