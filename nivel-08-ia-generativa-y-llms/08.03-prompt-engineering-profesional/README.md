# 8.3 · Prompt engineering profesional / Professional Prompt Engineering

[Castellano](#castellano) · [English](#english) · [← IA generativa y LLMs / Generative AI and LLMs](../README.md)

## Castellano

**8.3 · Prompt engineering profesional**

### Qué aprenderás

1. Rol, contexto y ejemplos
2. Formato de salida y razonar paso a paso
3. Iterar un prompt como un profesional

### Chuleta

- Un prompt es un encargo: rol, contexto y tarea
- Ejemplos, formato y paso a paso dan la forma
- Itera: un cambio cada vez, mismos casos

### Archivos

- [`es/chat.py`](es/chat.py)
- [`es/cinebot.py`](es/cinebot.py)
- [`es/prompt_1.txt`](es/prompt_1.txt)
- [`es/prompt_2.txt`](es/prompt_2.txt)
- [`es/prompt_3.txt`](es/prompt_3.txt)
- [`es/prompt_4.txt`](es/prompt_4.txt)
- [`es/prompt_5.txt`](es/prompt_5.txt)
- [`es/prompt_6.txt`](es/prompt_6.txt)
- [`es/prompt_7.txt`](es/prompt_7.txt)
- [`es/prompt_lab.py`](es/prompt_lab.py)
- [`es/steps.py`](es/steps.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python chat.py
```

Paquetes que usa: `uv add ollama`

Necesitas [Ollama](https://ollama.com) en marcha y el modelo descargado: `ollama pull qwen3:1.7b`

### Reto

> Escribe un prompt que saque de una reseña el sentimiento y tres palabras clave, siempre con el mismo formato.

**Solución** (se ve al principio del episodio 8.4):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el prompt de extracción y su salida real, con algún fallo de formato si lo hay.

## English

**8.3 · Professional Prompt Engineering**

### What you'll learn

1. Role, context and examples
2. Output format and step-by-step reasoning
3. Iterating on a prompt like a pro

### Cheat sheet

- A prompt is a brief: role, context, task
- Examples, format and step by step shape it
- Iterate: one change at a time, same test cases

### Files

- [`en/chat.py`](en/chat.py)
- [`en/cinebot.py`](en/cinebot.py)
- [`en/prompt_1.txt`](en/prompt_1.txt)
- [`en/prompt_2.txt`](en/prompt_2.txt)
- [`en/prompt_3.txt`](en/prompt_3.txt)
- [`en/prompt_4.txt`](en/prompt_4.txt)
- [`en/prompt_5.txt`](en/prompt_5.txt)
- [`en/prompt_6.txt`](en/prompt_6.txt)
- [`en/prompt_7.txt`](en/prompt_7.txt)
- [`en/prompt_lab.py`](en/prompt_lab.py)
- [`en/steps.py`](en/steps.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python chat.py
```

Packages it uses: `uv add ollama`

You need [Ollama](https://ollama.com) running and the model downloaded: `ollama pull qwen3:1.7b`

### Challenge

> Write a prompt that pulls the sentiment and three keywords out of a review, always in the same format.

**Solution** (shown at the start of episode 8.4):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
