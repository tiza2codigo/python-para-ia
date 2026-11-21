# 2.8 · Lambdas, map, filter y decoradores / Lambdas, map, filter and Decorators

[Castellano](#castellano) · [English](#english) · [← Python intermedio / Intermediate Python](../README.md)

## Castellano

**2.8 · Lambdas, map, filter y decoradores**

### Qué aprenderás

1. Las funciones también son valores
2. lambda, sorted con key, map y filter
3. Tu primer decorador

### Chuleta

- Sin paréntesis, la función es un valor
- lambda: de usar y tirar, ideal para key
- Un decorador envuelve: antes y después

### Archivos

- [`es/comprension.py`](es/comprension.py)
- [`es/decorators.py`](es/decorators.py)
- [`es/main.py`](es/main.py)
- [`es/mapfilter.py`](es/mapfilter.py)
- [`es/ranking.py`](es/ranking.py)
- [`es/values.py`](es/values.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python main.py
```

Paquetes que usa: `uv add models`

### Reto

> Escribe un decorador @log_calls que imprima el nombre de la función y sus argumentos cada vez que se llama.

**Solución** (se ve al principio del episodio 2.9):

- [`reto/es/log_calls.py`](reto/es/log_calls.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `@log_calls` aplicado a `format_duration`, con su salida.

## English

**2.8 · Lambdas, map, filter and Decorators**

### What you'll learn

1. Functions are values too
2. lambda, sorted with key, map and filter
3. Your first decorator

### Cheat sheet

- No parentheses: the function is a value
- lambda: a throwaway, perfect for key
- A decorator wraps: before and after

### Files

- [`en/comprension.py`](en/comprension.py)
- [`en/decorators.py`](en/decorators.py)
- [`en/main.py`](en/main.py)
- [`en/mapfilter.py`](en/mapfilter.py)
- [`en/ranking.py`](en/ranking.py)
- [`en/values.py`](en/values.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python main.py
```

Packages it uses: `uv add models`

### Challenge

> Write a @log_calls decorator that prints the function's name and its arguments every time it's called.

**Solution** (shown at the start of episode 2.9):

- [`reto/en/log_calls.py`](reto/en/log_calls.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
