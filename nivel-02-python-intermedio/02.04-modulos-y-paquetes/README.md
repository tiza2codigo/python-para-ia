# 2.4 · Módulos y paquetes / Modules and Packages

[Castellano](#castellano) · [English](#english) · [← Python intermedio / Intermediate Python](../README.md)

## Castellano

**2.4 · Módulos y paquetes**

### Qué aprenderás

1. import, from y as
2. La biblioteca estándar de Python
3. Crear tu propio módulo

### Chuleta

- import, from y as: caja, pieza y apodo
- La biblioteca estándar viene con Python; lo demás, con uv add
- Un .py es un módulo; sus pruebas, en el if

### Archivos

- [`es/main.py`](es/main.py)
- [`es/tonight.py`](es/tonight.py)
- [`es/utils.py`](es/utils.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python utils.py
```

### Reto

> Crea un módulo release_utils.py con una función days_until(date_text, today=None) que diga cuántos días faltan para un estreno escrito como AAAA-MM-DD.

**Solución** (se ve al principio del episodio 2.5):

- [`reto/es/release_utils.py`](reto/es/release_utils.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `days_until`, con `today=date(2026, 11, 20)` fijo y dos estrenos.

## English

**2.4 · Modules and Packages**

### What you'll learn

1. import, from and as
2. Python's standard library
3. Building your own module

### Cheat sheet

- import, from, as: box, tool, nickname
- The standard library ships with Python; the rest comes with uv add
- Any .py is a module; its tests go in the if

### Files

- [`en/main.py`](en/main.py)
- [`en/tonight.py`](en/tonight.py)
- [`en/utils.py`](en/utils.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python utils.py
```

### Challenge

> Create a module release_utils.py with a function days_until(date_text, today=None) that says how many days are left until a release date written as YYYY-MM-DD.

**Solution** (shown at the start of episode 2.5):

- [`reto/en/release_utils.py`](reto/en/release_utils.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
