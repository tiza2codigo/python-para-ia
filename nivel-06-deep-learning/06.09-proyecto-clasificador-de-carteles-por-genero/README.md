# 6.9 · Proyecto: clasificador de carteles por género / Project: Poster Genre Classifier

[Castellano](#castellano) · [English](#english) · [← Deep learning / Deep Learning](../README.md)

## Castellano

**6.9 · Proyecto: clasificador de carteles por género**

### Qué aprenderás

1. Un proyecto de visión, de los datos al modelo
2. Evaluarlo género a género
3. Usarlo desde CineBot

### Chuleta

- Una neurona pondera y activa; en capas, una red
- El bucle: predecir, pérdida, gradientes y paso
- Reutilizar modelos: transfer learning

### Archivos

- [`es/colab.ipynb`](es/colab.ipynb)
- [`es/src/cinebot/cli.py`](es/src/cinebot/cli.py)
- [`es/src/cinebot/vision.py`](es/src/cinebot/vision.py)
- [`es/tests/test_vision.py`](es/tests/test_vision.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python tests/test_vision.py
```
Los notebooks están pensados para Google Colab con GPU (Archivo → Subir notebook; Entorno de ejecución → Cambiar tipo → GPU). También funcionan en local, más despacio.

Paquetes que usa: `uv add pandas pillow scikit-learn torch torchvision`

Los carteles están en [`datos/carteles/`](../../datos/carteles).

### Reto

> Escribe una función que convierta una reseña en una lista de palabras en minúsculas, sin signos de puntuación.

**Solución** (se ve al principio del episodio 7.1):

- [`reto/es/reviews.ipynb`](reto/es/reviews.ipynb)

*Cómo se resuelve:* `tokenize(text)` con `re.findall(r"\w+", text.lower())`, sobre una reseña de ejemplo, con la salida real. Ana: «acabas de tokenizar».

## English

**6.9 · Project: Poster Genre Classifier**

### What you'll learn

1. A vision project, from data to saved model
2. Evaluating it genre by genre
3. Using it from CineBot

### Cheat sheet

- A neuron weighs and activates; in layers, a network
- The loop: predict, loss, gradients, step
- Reuse models: transfer learning

### Files

- [`en/colab.ipynb`](en/colab.ipynb)
- [`en/src/cinebot/cli.py`](en/src/cinebot/cli.py)
- [`en/src/cinebot/vision.py`](en/src/cinebot/vision.py)
- [`en/tests/test_vision.py`](en/tests/test_vision.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python tests/test_vision.py
```
The notebooks are meant for Google Colab with a GPU (File → Upload notebook; Runtime → Change runtime type → GPU). They also run locally, just slower.

Packages it uses: `uv add pandas pillow scikit-learn torch torchvision`

The posters are in [`datos/carteles/`](../../datos/carteles).

### Challenge

> Write a function that turns a review into a list of lowercase words, without punctuation.

**Solution** (shown at the start of episode 7.1):

- [`reto/en/reviews.ipynb`](reto/en/reviews.ipynb)
