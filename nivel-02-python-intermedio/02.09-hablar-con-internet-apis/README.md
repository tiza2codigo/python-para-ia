# 2.9 · Hablar con internet: APIs / Talking to the Internet: APIs

[Castellano](#castellano) · [English](#english) · [← Python intermedio / Intermediate Python](../README.md)

## Castellano

**2.9 · Hablar con internet: APIs**

### Qué aprenderás

1. Qué es una API y cómo funciona HTTP
2. Pedir datos con httpx y leer JSON
3. Códigos de estado y claves secretas en .env

### Chuleta

- Una API es un camarero: pides con GET y te trae JSON
- httpx.get, .status_code y .json() te dan el dato
- 200 bien, 4xx tu pedido, 5xx la cocina; claves en .env

### Archivos

- [`es/.env.example`](es/.env.example)
- [`es/temperature.py`](es/temperature.py)
- [`es/tmdb.py`](es/tmdb.py)
- [`es/tmdb_error_401.py`](es/tmdb_error_401.py)
- [`es/weather.py`](es/weather.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python weather.py
```

Paquetes que usa: `uv add httpx python-dotenv`

Las claves van en un archivo `.env` que **no** se sube a Git (mira `.env.example` si lo hay).

### Reto

> Con Open-Meteo, escribe una función que diga si mañana conviene plan de cine, porque llueve, o plan al aire libre.

**Solución** (se ve al principio del episodio 2.10):

- [`reto/es/tomorrow.py`](reto/es/tomorrow.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `cinema_or_outdoors()`, con su salida real.

## English

**2.9 · Talking to the Internet: APIs**

### What you'll learn

1. What an API is and how HTTP works
2. Requesting data with httpx and reading JSON
3. Status codes and secret keys in .env

### Cheat sheet

- An API is a waiter: you order with GET and get JSON back
- httpx.get, .status_code and .json() get you the data
- 200 good, 4xx your order, 5xx the kitchen; keys in .env

### Files

- [`en/.env.example`](en/.env.example)
- [`en/temperature.py`](en/temperature.py)
- [`en/tmdb.py`](en/tmdb.py)
- [`en/tmdb_error_401.py`](en/tmdb_error_401.py)
- [`en/weather.py`](en/weather.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python weather.py
```

Packages it uses: `uv add httpx python-dotenv`

Keys go in a `.env` file that is **never** committed to Git (see `.env.example` if there is one).

### Challenge

> Using Open-Meteo, write a function that tells you whether tomorrow calls for a movie night, because it's going to rain, or a day outdoors.

**Solution** (shown at the start of episode 2.10):

- [`reto/en/tomorrow.py`](reto/en/tomorrow.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
