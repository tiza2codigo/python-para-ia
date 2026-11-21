# 2.5 · Clases y objetos / Classes and Objects

[Castellano](#castellano) · [English](#english) · [← Python intermedio / Intermediate Python](../README.md)

## Castellano

**2.5 · Clases y objetos**

### Qué aprenderás

1. Qué es una clase y qué es un objeto
2. __init__ y los atributos
3. Métodos y self

### Chuleta

- Clase = molde; objeto = cada galleta
- __init__ guarda los atributos en self
- Los métodos reciben self: esta galleta

### Archivos

- [`es/movie.py`](es/movie.py)
- [`es/movie_error_self.py`](es/movie_error_self.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python movie.py
```

### Reto

> Crea una clase User con un nombre y una lista de películas vistas, con los métodos watch(movie) y count().

**Solución** (se ve al principio del episodio 2.6):

- [`reto/es/user.py`](reto/es/user.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `User`, con `self.watched = []` en `__init__`, y dos usuarios que no comparten lista.

## English

**2.5 · Classes and Objects**

### What you'll learn

1. What classes and objects are
2. __init__ and attributes
3. Methods and self

### Cheat sheet

- Class = cutter; object = each cookie
- __init__ stores the attributes on self
- Methods get self: this very cookie

### Files

- [`en/movie.py`](en/movie.py)
- [`en/movie_error_self.py`](en/movie_error_self.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python movie.py
```

### Challenge

> Create a User class with a name and a list of watched movies, plus two methods: watch(movie) and count().

**Solution** (shown at the start of episode 2.6):

- [`reto/en/user.py`](reto/en/user.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
