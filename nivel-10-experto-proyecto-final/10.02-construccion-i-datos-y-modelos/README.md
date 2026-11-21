# 10.2 · Construcción I: datos y modelos / Build I: Data and Models

[Castellano](#castellano) · [English](#english) · [← Experto: proyecto final / Expert: Final Project](../README.md)

## Castellano

**10.2 · Construcción I: datos y modelos**

### Qué aprenderás

1. Integrar recomendador, carteles y sentimiento
2. Una sola forma de cargar datos y modelos
3. Depurar paso a paso con breakpoint

### Chuleta

- Un sitio carga todo, una sola vez
- Un solo identificador: movie_id
- Verde no es correcto: mira y depura

### Archivos

- [`es/scripts/try_card.py`](es/scripts/try_card.py)
- [`es/scripts/try_speed.py`](es/scripts/try_speed.py)
- [`es/scripts/try_speed_old.py`](es/scripts/try_speed_old.py)
- [`es/src/cinebot/card.py`](es/src/cinebot/card.py)
- [`es/src/cinebot/config.py`](es/src/cinebot/config.py)
- [`es/src/cinebot/data.py`](es/src/cinebot/data.py)
- [`es/src/cinebot/ml.py`](es/src/cinebot/ml.py)
- [`es/src/cinebot/services.py`](es/src/cinebot/services.py)
- [`es/tests/test_v1.py`](es/tests/test_v1.py)
- [`es/README.md`](es/README.md)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python scripts/try_card.py
```

Paquetes que usa: `uv add joblib numpy pandas pydantic_settings pytest scikit-learn`

Los carteles están en [`datos/carteles/`](../../datos/carteles).

### Reto

> Añade a movie_card un campo explanation con una frase que diga por qué se recomiendan las parecidas.

**Solución** (se ve al principio del episodio 10.3):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el campo `explanation`, con su salida real.

## English

**10.2 · Build I: Data and Models**

### What you'll learn

1. Wiring up recommender, posters, sentiment
2. One single way to load data and models
3. Debugging step by step with breakpoint

### Cheat sheet

- One place loads it all, only once
- One single identifier: movie_id
- Green isn't right: look, then debug

### Files

- [`en/scripts/try_card.py`](en/scripts/try_card.py)
- [`en/scripts/try_speed.py`](en/scripts/try_speed.py)
- [`en/scripts/try_speed_old.py`](en/scripts/try_speed_old.py)
- [`en/src/cinebot/card.py`](en/src/cinebot/card.py)
- [`en/src/cinebot/config.py`](en/src/cinebot/config.py)
- [`en/src/cinebot/data.py`](en/src/cinebot/data.py)
- [`en/src/cinebot/ml.py`](en/src/cinebot/ml.py)
- [`en/src/cinebot/services.py`](en/src/cinebot/services.py)
- [`en/tests/test_v1.py`](en/tests/test_v1.py)
- [`en/README.md`](en/README.md)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python scripts/try_card.py
```

Packages it uses: `uv add joblib numpy pandas pydantic_settings pytest scikit-learn`

The posters are in [`datos/carteles/`](../../datos/carteles).

### Challenge

> Add an explanation field to movie_card with a sentence that says why the similar movies are recommended.

**Solution** (shown at the start of episode 10.3):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
