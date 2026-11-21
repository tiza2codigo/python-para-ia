# 2.11 · Proyecto: CineBot v0 / Project: CineBot v0

[Castellano](#castellano) · [English](#english) · [← Python intermedio / Intermediate Python](../README.md)

## Castellano

**2.11 · Proyecto: CineBot v0**

### Qué aprenderás

1. Organizar un proyecto en módulos
2. Unir clases, archivos, errores y tests
3. Revisar código como en una empresa

### Chuleta

- Estructura: módulos con una sola tarea
- Robustez: errores y datos bajo control
- Pruebas: tests, ruff y una segunda mirada

### Archivos

- [`es/demo.py`](es/demo.py)
- [`es/movies.json`](es/movies.json)
- [`es/pyproject.toml`](es/pyproject.toml)
- [`es/src/cinebot/cli.py`](es/src/cinebot/cli.py)
- [`es/src/cinebot/models.py`](es/src/cinebot/models.py)
- [`es/src/cinebot/storage.py`](es/src/cinebot/storage.py)
- [`es/tests/test_collection.py`](es/tests/test_collection.py)
- [`es/tests/test_storage.py`](es/tests/test_storage.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python demo.py
```

Paquetes que usa: `uv add pytest`

### Reto

> Añade a CineBot v0 una opción para buscar por texto en el título, sin distinguir mayúsculas, y escribe su test.

**Solución** (se ve al principio del episodio 3.1):

- [`reto/es/fragmentos.md`](reto/es/fragmentos.md) · trozos de código que solo se ven en parte
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:*

- la búsqueda en CineBot v0.
- `search(text)` en `Collection`, con `text.lower() in m.title.lower()`, y un test con dos casos (uno que encuentra y otro que no).

## English

**2.11 · Project: CineBot v0**

### What you'll learn

1. Organizing a project into modules
2. Combining classes, files, errors and tests
3. Reviewing code like a real team

### Cheat sheet

- Structure: modules with one job each
- Robustness: handled errors, saved data
- Testing: tests, ruff and a second look

### Files

- [`en/demo.py`](en/demo.py)
- [`en/movies.json`](en/movies.json)
- [`en/pyproject.toml`](en/pyproject.toml)
- [`en/src/cinebot/cli.py`](en/src/cinebot/cli.py)
- [`en/src/cinebot/models.py`](en/src/cinebot/models.py)
- [`en/src/cinebot/storage.py`](en/src/cinebot/storage.py)
- [`en/tests/test_collection.py`](en/tests/test_collection.py)
- [`en/tests/test_storage.py`](en/tests/test_storage.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python demo.py
```

Packages it uses: `uv add pytest`

### Challenge

> Add an option to CineBot v0 that searches the titles for a piece of text, ignoring upper and lower case, and write its test.

**Solution** (shown at the start of episode 3.1):

- [`reto/en/fragments.md`](reto/en/fragments.md) · code that is only partly shown
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
