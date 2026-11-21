# 4.4 · Probabilidad y estadística esenciales / Essential Probability and Statistics

[Castellano](#castellano) · [English](#english) · [← Matemáticas para IA / Math for AI](../README.md)

## Castellano

**4.4 · Probabilidad y estadística esenciales**

### Qué aprenderás

1. Media, mediana, varianza y desviación típica
2. La distribución normal: la campana
3. Probabilidad condicionada y Bayes

### Chuleta

- Media y mediana dan el centro; la desviación, lo disperso
- Sumar muchas cosas pequeñas da una campana
- Bayes: cuenta solo dentro de lo que ya sabes

### Archivos

- [`es/dice.py`](es/dice.py)
- [`es/reviews.py`](es/reviews.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python dice.py
```

Paquetes que usa: `uv add numpy`

### Reto

> En el catálogo, calcula la probabilidad de que una película tenga nota mayor que 7 sabiendo que es un documental, y compárala con la de cualquier película.

**Solución** (se ve al principio del episodio 4.5):

- [`reto/es/challenge.py`](reto/es/challenge.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* la probabilidad condicionada para los documentales, frente a la general, con los valores reales.

## English

**4.4 · Essential Probability and Statistics**

### What you'll learn

1. Mean, median, variance and standard deviation
2. The normal distribution: the bell curve
3. Conditional probability and Bayes

### Cheat sheet

- Mean and median give the center; std dev, the spread
- Adding up many small things gives a bell curve
- Bayes: count only inside what you already know

### Files

- [`en/dice.py`](en/dice.py)
- [`en/reviews.py`](en/reviews.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python dice.py
```

Packages it uses: `uv add numpy`

### Challenge

> In the catalog, find the probability that a movie has a rating above 7 given that it's a documentary, and compare it with the probability for any movie.

**Solution** (shown at the start of episode 4.5):

- [`reto/en/challenge.py`](reto/en/challenge.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
