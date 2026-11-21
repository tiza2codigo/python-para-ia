# 0.4 · uv y entornos virtuales / uv and Virtual Environments

[Castellano](#castellano) · [English](#english) · [← Arranque / Getting Started](../README.md)

## Castellano

**0.4 · uv y entornos virtuales**

### Qué aprenderás

1. Qué es un paquete y qué es PyPI
2. Por qué cada proyecto necesita su entorno
3. Crear un proyecto con uv init, add y run

### Chuleta

- Paquete: código compartido, desde PyPI
- Un proyecto, un entorno virtual. Siempre
- uv init crea, uv add añade, uv run ejecuta

### Archivos

- [`es/pyproject.toml`](es/pyproject.toml)
- [`es/src/cinebot/__init__.py`](es/src/cinebot/__init__.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Abre la carpeta en VS Code y ejecuta cada programa desde la terminal:

```bash
python __init__.py
```

### Reto

> Crea un segundo proyecto llamado pruebas con uv, añade el paquete emoji y escribe un programa que imprima «Hora de cine» con el emoji de las palomitas.

**Solución** (se ve al principio del episodio 0.5):

- [`reto/es/src/pruebas/__init__.py`](reto/es/src/pruebas/__init__.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `uv init pruebas`, `uv add emoji` y el código con `emoji.emojize(...)` y su salida 🍿.

## English

**0.4 · uv and Virtual Environments**

### What you'll learn

1. What a package is, and what PyPI is
2. Why projects need their own environment
3. A project with uv init, add and run

### Cheat sheet

- Package: shared code, from PyPI
- One project, one environment. Always
- uv init creates, uv add adds, uv run runs

### Files

- [`en/pyproject.toml`](en/pyproject.toml)
- [`en/src/cinebot/__init__.py`](en/src/cinebot/__init__.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Open the folder in VS Code and run each program from the terminal:

```bash
python __init__.py
```

### Challenge

> Create a second project called playground with uv, add the emoji package, and write a program that prints “Movie time” with the popcorn emoji.

**Solution** (shown at the start of episode 0.5):

- [`reto/en/src/playground/__init__.py`](reto/en/src/playground/__init__.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
