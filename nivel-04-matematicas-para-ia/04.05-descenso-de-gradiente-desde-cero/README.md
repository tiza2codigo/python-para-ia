# 4.5 · Descenso de gradiente desde cero / Gradient Descent from Scratch

[Castellano](#castellano) · [English](#english) · [← Matemáticas para IA / Math for AI](../README.md)

## Castellano

**4.5 · Descenso de gradiente desde cero**

### Qué aprenderás

1. La función de error: cuánto se equivoca un modelo
2. Descenso de gradiente: tasa de aprendizaje e iteraciones
3. Ajustar una recta solo con NumPy

### Chuleta

- Vectores: una película es una flecha, y el coseno mide el parecido
- Gradiente: la brújula cuesta arriba; el descenso baja el error paso a paso
- Probabilidad: medias, campanas y datos que cambian lo que esperas

### Archivos

- [`es/descent.py`](es/descent.py)
- [`es/descent_tasa_001.py`](es/descent_tasa_001.py)
- [`es/descent_tasa_003.py`](es/descent_tasa_003.py)
- [`es/descent_tasa_01.py`](es/descent_tasa_01.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python descent.py
```

Paquetes que usa: `uv add numpy`

### Reto

> Con tu descenso de gradiente, ajusta una recta que prediga la nota de una película a partir de su duración en horas, con el catálogo.

**Solución** (se ve al principio del episodio 5.1):

- [`reto/es/challenge.py`](reto/es/challenge.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:*

- la recta nota-duración ajustada con el descenso de gradiente propio.
- Se enseñan los `w` y `b` reales, frente a `np.polyfit`, y la nube de puntos con la recta.
- Conclusión honesta: la duración influye poco en la nota. Ana: «acabas de entrenar tu primer modelo; hoy le ponemos nombre a todo eso».

## English

**4.5 · Gradient Descent from Scratch**

### What you'll learn

1. The error function: how wrong a model is
2. Gradient descent: learning rate and iterations
3. Fitting a line with nothing but NumPy

### Cheat sheet

- Vectors: a movie is an arrow, and cosine measures similarity
- Gradient: a compass pointing uphill; descent lowers the error step by step
- Probability: averages, bell curves, and data that change what you expect

### Files

- [`en/descent.py`](en/descent.py)
- [`en/descent_tasa_001.py`](en/descent_tasa_001.py)
- [`en/descent_tasa_003.py`](en/descent_tasa_003.py)
- [`en/descent_tasa_01.py`](en/descent_tasa_01.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python descent.py
```

Packages it uses: `uv add numpy`

### Challenge

> Using your own gradient descent, fit a line that predicts a movie's rating from its length in hours, using the catalog.

**Solution** (shown at the start of episode 5.1):

- [`reto/en/challenge.py`](reto/en/challenge.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
