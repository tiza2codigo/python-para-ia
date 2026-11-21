# 1.6 · Repetir con bucles / Repeating with Loops

[Castellano](#castellano) · [English](#english) · [← Python desde cero / Python from Scratch](../README.md)

## Castellano

**1.6 · Repetir con bucles**

### Qué aprenderás

1. while: repetir mientras se cumpla algo
2. for y range: contar y recorrer
3. break y continue: mandar en el bucle

### Chuleta

- while repite mientras se cumpla la condición: algo debe cambiar en cada vuelta
- for recorre uno a uno; range(inicio, fin, paso) no incluye el fin
- break te baja de la noria; continue salta a la vuelta siguiente

### Archivos

- [`es/countdown.py`](es/countdown.py)
- [`es/guess.py`](es/guess.py)
- [`es/laps.py`](es/laps.py)
- [`es/letters.py`](es/letters.py)
- [`es/loop.py`](es/loop.py)
- [`es/rows.py`](es/rows.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Abre la carpeta en VS Code y ejecuta cada programa desde la terminal:

```bash
python guess.py
```

### Reto

> Programa que pide notas de películas una a una hasta que escribas «fin», y al final muestra cuántas notas has metido y su media.

**Solución** (se ve al principio del episodio 1.7):

- [`reto/es/average.py`](reto/es/average.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el bucle de notas con `break`, el acumulador y el contador, y la protección contra dividir entre cero. Ana adelanta que con una lista sería más sencillo.

## English

**1.6 · Repeating with Loops**

### What you'll learn

1. while: repeat as long as something holds
2. for and range: count and walk through
3. break and continue: steer the loop

### Cheat sheet

- while repeats as long as its condition holds: something must change each lap
- for walks through one by one; range(start, stop, step) never includes the stop
- break gets you off the wheel; continue skips to the next lap

### Files

- [`en/countdown.py`](en/countdown.py)
- [`en/guess.py`](en/guess.py)
- [`en/laps.py`](en/laps.py)
- [`en/letters.py`](en/letters.py)
- [`en/loop.py`](en/loop.py)
- [`en/rows.py`](en/rows.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Open the folder in VS Code and run each program from the terminal:

```bash
python guess.py
```

### Challenge

> Write a program that asks for movie ratings one by one until you type “done,” then shows how many you entered and their average.

**Solution** (shown at the start of episode 1.7):

- [`reto/en/average.py`](reto/en/average.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
