# 2.1 · Comprensiones / Comprehensions

[Castellano](#castellano) · [English](#english) · [← Python intermedio / Intermediate Python](../README.md)

## Castellano

**2.1 · Comprensiones**

### Qué aprenderás

1. Listas por comprensión
2. Diccionarios y sets por comprensión
3. Cuándo no usarlas

### Chuleta

- Una comprensión es un for con append, en una línea
- [ ] lista · {k: v} diccionario · {x} set
- Si no se lee de un vistazo, bucle normal

### Archivos

- [`es/comprehensions.py`](es/comprehensions.py)
- [`es/durations.py`](es/durations.py)
- [`es/good.py`](es/good.py)
- [`es/pairs.py`](es/pairs.py)
- [`es/pairs_leo.py`](es/pairs_leo.py)
- [`es/quiz.py`](es/quiz.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python good.py
```

### Reto

> Dada una lista de títulos, crea con una comprensión un diccionario título → número de letras sin contar espacios, solo para los títulos de más de una palabra.

**Solución** (se ve al principio del episodio 2.2):

- [`reto/es/letters.py`](reto/es/letters.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* la comprensión de diccionario, ejecutada con 4 títulos.

## English

**2.1 · Comprehensions**

### What you'll learn

1. List comprehensions
2. Dictionary and set comprehensions
3. When not to use them

### Cheat sheet

- A comprehension is a for plus an append, in one line
- [ ] list · {k: v} dictionary · {x} set
- If it isn't clear at a glance, use a loop

### Files

- [`en/comprehensions.py`](en/comprehensions.py)
- [`en/durations.py`](en/durations.py)
- [`en/good.py`](en/good.py)
- [`en/pairs.py`](en/pairs.py)
- [`en/pairs_leo.py`](en/pairs_leo.py)
- [`en/quiz.py`](en/quiz.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python good.py
```

### Challenge

> Given a list of titles, use a comprehension to build a dictionary of title → number of letters, not counting spaces, only for titles with more than one word.

**Solution** (shown at the start of episode 2.2):

- [`reto/en/letters.py`](reto/en/letters.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
