# 7.7 · Proyecto: sentimiento de reseñas / Project: Review Sentiment

[Castellano](#castellano) · [English](#english) · [← NLP y Transformers / NLP and Transformers](../README.md)

## Castellano

**7.7 · Proyecto: sentimiento de reseñas**

### Qué aprenderás

1. Clasificar todas las reseñas de CineBot
2. Resumir el sentimiento por película
3. Añadir el sentimiento al recomendador

### Chuleta

- Del texto a los números: tokens, bolsa y TF-IDF
- Embeddings y atención: significado y contexto
- Modelos preentrenados que ajustas a tu tarea

### Archivos

- [`es/classify.py`](es/classify.py)
- [`es/people.py`](es/people.py)
- [`es/src/cinebot/cli.py`](es/src/cinebot/cli.py)
- [`es/src/cinebot/ml.py`](es/src/cinebot/ml.py)
- [`es/src/cinebot/nlp.py`](es/src/cinebot/nlp.py)
- [`es/tests/test_nlp.py`](es/tests/test_nlp.py)
- [`es/traps.py`](es/traps.py)
- [`es/try_nlp.py`](es/try_nlp.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python try_nlp.py
```

Paquetes que usa: `uv add joblib numpy pandas scikit-learn transformers`

### Reto

> Escribe una función que cuente las palabras de un texto y estime sus tokens multiplicando por 1,3. Compárala con un tokenizador real.

**Solución** (se ve al principio del episodio 8.1):

- [`reto/es/tokens.py`](reto/es/tokens.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el estimador de tokens (palabras × 1,3) frente al tokenizador real, para dos textos, con la salida real.

## English

**7.7 · Project: Review Sentiment**

### What you'll learn

1. Classify every CineBot review
2. Sum up the sentiment per movie
3. Add sentiment to the recommender

### Cheat sheet

- From text to numbers: tokens, bags and TF-IDF
- Embeddings and attention: meaning and context
- Pretrained models you fine-tune for your task

### Files

- [`en/classify.py`](en/classify.py)
- [`en/people.py`](en/people.py)
- [`en/src/cinebot/cli.py`](en/src/cinebot/cli.py)
- [`en/src/cinebot/ml.py`](en/src/cinebot/ml.py)
- [`en/src/cinebot/nlp.py`](en/src/cinebot/nlp.py)
- [`en/tests/test_nlp.py`](en/tests/test_nlp.py)
- [`en/traps.py`](en/traps.py)
- [`en/try_nlp.py`](en/try_nlp.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python try_nlp.py
```

Packages it uses: `uv add joblib numpy pandas scikit-learn transformers`

### Challenge

> Write a function that counts the words in a text and estimates its tokens by multiplying by 1.3. Compare it with a real tokenizer.

**Solution** (shown at the start of episode 8.1):

- [`reto/en/tokens.py`](reto/en/tokens.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
