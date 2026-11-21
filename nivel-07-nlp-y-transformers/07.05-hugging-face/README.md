# 7.5 · Hugging Face / Hugging Face

[Castellano](#castellano) · [English](#english) · [← NLP y Transformers / NLP and Transformers](../README.md)

## Castellano

**7.5 · Hugging Face**

### Qué aprenderás

1. El Hub: modelos y datos para todos
2. Pipelines: una tarea en cinco líneas
3. Tokenizadores y modelos, por dentro

### Chuleta

- El Hub: modelos con tarjeta y licencia
- pipeline = tokenizador + modelo + posproceso
- Subpalabras: lo raro, a trozos

### Archivos

- [`es/colab.ipynb`](es/colab.ipynb)

### Cómo ejecutarlo

Los notebooks están pensados para Google Colab con GPU (Archivo → Subir notebook; Entorno de ejecución → Cambiar tipo → GPU). También funcionan en local, más despacio.

Paquetes que usa: `uv add pandas transformers`

### Reto

> Cuenta cuántos tokens da el tokenizador para una reseña en castellano y para la misma en inglés.

**Solución** (se ve al principio del episodio 7.6):

- [`reto/reto.ipynb`](reto/reto.ipynb)

*Cómo se resuelve:* los tokens de la reseña en los dos idiomas, con los recuentos reales.

## English

**7.5 · Hugging Face**

### What you'll learn

1. The Hub: models and data for everyone
2. Pipelines: a task in five lines
3. Tokenizers and models, inside out

### Cheat sheet

- The Hub: models with a card and a license
- pipeline = tokenizer + model + post-processing
- Subwords: rare words, in pieces

### Files

- [`en/colab.ipynb`](en/colab.ipynb)

### How to run it

The notebooks are meant for Google Colab with a GPU (File → Upload notebook; Runtime → Change runtime type → GPU). They also run locally, just slower.

Packages it uses: `uv add pandas transformers`

### Challenge

> Count how many tokens the tokenizer gives you for a review in Spanish and for the same review in English.

**Solution** (shown at the start of episode 7.6):

- [`reto/reto.ipynb`](reto/reto.ipynb)
