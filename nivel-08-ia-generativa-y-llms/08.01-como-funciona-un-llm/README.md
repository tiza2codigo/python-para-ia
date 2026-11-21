# 8.1 · Cómo funciona un LLM / How an LLM Works

[Castellano](#castellano) · [English](#english) · [← IA generativa y LLMs / Generative AI and LLMs](../README.md)

## Castellano

**8.1 · Cómo funciona un LLM**

### Qué aprenderás

1. Predecir el siguiente token
2. Preentrenamiento, instrucciones y preferencias
3. La ventana de contexto

### Chuleta

- Un LLM predice el siguiente token, una y otra vez
- Se fabrica en tres fases: preentrenar, instruir y preferir
- Lo que no cabe en la ventana, no existe

### Archivos

- [`es/generate.py`](es/generate.py)
- [`es/next_token.py`](es/next_token.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python next_token.py
```

Paquetes que usa: `uv add torch transformers`

### Reto

> ¿Cuántas palabras caben, más o menos, en una ventana de 8.000 tokens en castellano y en inglés? Mídelo con un texto de muestra y el tokenizador real.

**Solución** (se ve al principio del episodio 8.2):

- [`reto/es/tokens_per_word.py`](reto/es/tokens_per_word.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* los tokens por palabra en los dos idiomas y cuántas palabras caben en 8.000 tokens.

## English

**8.1 · How an LLM Works**

### What you'll learn

1. Predicting the next token
2. Pretraining, instructions and preferences
3. The context window

### Cheat sheet

- An LLM predicts the next token, over and over
- It's built in three phases: pretrain, instruct, prefer
- What doesn't fit in the window doesn't exist

### Files

- [`en/generate.py`](en/generate.py)
- [`en/next_token.py`](en/next_token.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python next_token.py
```

Packages it uses: `uv add torch transformers`

### Challenge

> Roughly how many words fit in an 8,000-token window, in English and in Spanish? Measure it with a sample text and the real tokenizer.

**Solution** (shown at the start of episode 8.2):

- [`reto/en/tokens_per_word.py`](reto/en/tokens_per_word.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
