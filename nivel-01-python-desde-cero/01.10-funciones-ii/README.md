# 1.10 · Funciones II / Functions II

[Castellano](#castellano) · [English](#english) · [← Python desde cero / Python from Scratch](../README.md)

## Castellano

**1.10 · Funciones II**

### Qué aprenderás

1. Valores por defecto y argumentos por nombre
2. *args y **kwargs
3. Ámbito, docstrings y type hints

### Chuleta

- Valores de fábrica y nombres: llamadas claras
- *args junta en una tupla; **kwargs, en un diccionario
- Lo de dentro se queda dentro; docstring y type hints documentan

### Archivos

- [`es/hook.py`](es/hook.py)
- [`es/is_allowed.py`](es/is_allowed.py)
- [`es/movie_card.py`](es/movie_card.py)
- [`es/tools.py`](es/tools.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Abre la carpeta en VS Code y ejecuta cada programa desde la terminal:

```bash
python hook.py
```

### Reto

> Escribe una función average(*ratings) con type hints y docstring que acepte cualquier número de notas y devuelva 0 si no recibe ninguna.

**Solución** (se ve al principio del episodio 1.11):

- [`reto/es/average.py`](reto/es/average.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `average(*ratings)` con type hints y docstring, probada con 0, 1 y 3 notas.

## English

**1.10 · Functions II**

### What you'll learn

1. Default values and keyword arguments
2. *args and **kwargs
3. Scope, docstrings and type hints

### Cheat sheet

- Defaults and names make calls clear
- *args fills a tuple; **kwargs, a dictionary
- What's inside stays inside; docstrings and hints document

### Files

- [`en/hook.py`](en/hook.py)
- [`en/is_allowed.py`](en/is_allowed.py)
- [`en/movie_card.py`](en/movie_card.py)
- [`en/tools.py`](en/tools.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Open the folder in VS Code and run each program from the terminal:

```bash
python hook.py
```

### Challenge

> Write a function average(*ratings) with type hints and a docstring that takes any number of ratings and returns 0 if it gets none.

**Solution** (shown at the start of episode 1.11):

- [`reto/en/average.py`](reto/en/average.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
