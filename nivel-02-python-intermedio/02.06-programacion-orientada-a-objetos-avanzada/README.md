# 2.6 · Programación orientada a objetos avanzada / Advanced Object-Oriented Programming

[Castellano](#castellano) · [English](#english) · [← Python intermedio / Intermediate Python](../README.md)

## Castellano

**2.6 · Programación orientada a objetos avanzada**

### Qué aprenderás

1. Herencia: un molde que parte de otro
2. Métodos especiales: __str__, __len__ y __eq__
3. Dataclasses: clases sin escribir de más

### Chuleta

- Herencia: un molde que parte de otro, con super()
- __str__, __len__ y __eq__: tu clase habla Python
- @dataclass escribe __init__, __repr__ y __eq__ por ti

### Archivos

- [`es/main.py`](es/main.py)
- [`es/main_demo_error.py`](es/main_demo_error.py)
- [`es/models.py`](es/models.py)
- [`es/movie.py`](es/movie.py)
- [`es/user.py`](es/user.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python movie.py
```

### Reto

> Añade a Collection un método best(n), que devuelva las n películas mejor valoradas, y un __contains__, para poder escribir "Coco" in collection con títulos.

**Solución** (se ve al principio del episodio 2.7):

- [`reto/es/main.py`](reto/es/main.py)
- [`reto/es/models.py`](reto/es/models.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `best(n)` y `__contains__`, con el `any(...)` explicado.

## English

**2.6 · Advanced Object-Oriented Programming**

### What you'll learn

1. Inheritance: one mold built from another
2. Special methods: __str__, __len__ and __eq__
3. Dataclasses: classes without the boilerplate

### Cheat sheet

- Inheritance: one mold built from another, with super()
- __str__, __len__ and __eq__: your class speaks Python
- @dataclass writes __init__, __repr__ and __eq__ for you

### Files

- [`en/main.py`](en/main.py)
- [`en/main_demo_error.py`](en/main_demo_error.py)
- [`en/models.py`](en/models.py)
- [`en/movie.py`](en/movie.py)
- [`en/user.py`](en/user.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python movie.py
```

### Challenge

> Add a best(n) method to Collection that returns the n highest-rated movies, and a __contains__ method so you can write "Coco" in collection using titles.

**Solution** (shown at the start of episode 2.7):

- [`reto/en/main.py`](reto/en/main.py)
- [`reto/en/models.py`](reto/en/models.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
