# 1.11 · Proyecto: Quiz de cine / Project: Movie Quiz

[Castellano](#castellano) · [English](#english) · [← Python desde cero / Python from Scratch](../README.md)

## Castellano

**1.11 · Proyecto: Quiz de cine**

### Qué aprenderás

1. Planificar un programa antes de escribirlo
2. Unir todo el nivel 1 en un juego
3. Probarlo, arreglarlo y mejorarlo

### Chuleta

- Programar es dividir en piezas pequeñas
- Los datos viven en listas y diccionarios
- Las funciones ordenan el programa

### Archivos

- [`es/quiz.py`](es/quiz.py)
- [`es/quiz_v2a_ask_fallo.py`](es/quiz_v2a_ask_fallo.py)
- [`es/quiz_v3a_play_fallo.py`](es/quiz_v3a_play_fallo.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Abre la carpeta en VS Code y ejecuta cada programa desde la terminal:

```bash
python quiz.py
```

### Reto

> Añade al quiz un modo difícil en el que fallar resta un punto, y guarda la mejor puntuación mientras el programa siga abierto.

**Solución** (se ve al principio del episodio 2.1):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:*

- el modo difícil del quiz.
- Un parámetro `hard: bool` resta un punto al fallar.
- Una variable `best` vive fuera del bucle de partidas y se actualiza con `if score > best`.

## English

**1.11 · Project: Movie Quiz**

### What you'll learn

1. Plan a program before you write it
2. Combine all of level 1 in one game
3. Test it, fix it and improve it

### Cheat sheet

- Programming is splitting into small pieces
- Data lives in lists and dictionaries
- Functions keep the program organized

### Files

- [`en/quiz.py`](en/quiz.py)
- [`en/quiz_v2a_ask_fallo.py`](en/quiz_v2a_ask_fallo.py)
- [`en/quiz_v3a_play_fallo.py`](en/quiz_v3a_play_fallo.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Open the folder in VS Code and run each program from the terminal:

```bash
python quiz.py
```

### Challenge

> Add a hard mode to the quiz where a wrong answer costs you a point, and keep the best score for as long as the program stays open.

**Solution** (shown at the start of episode 2.1):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
