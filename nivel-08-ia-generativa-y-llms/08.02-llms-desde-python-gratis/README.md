# 8.2 · LLMs desde Python, gratis / LLMs from Python, for Free

[Castellano](#castellano) · [English](#english) · [← IA generativa y LLMs / Generative AI and LLMs](../README.md)

## Castellano

**8.2 · LLMs desde Python, gratis**

### Qué aprenderás

1. Modelos en tu ordenador con Ollama
2. Llamar a un modelo desde Python, con streaming
3. APIs comerciales: claves, tokens y límites

### Chuleta

- Ollama: modelos en tu ordenador, gratis y privados
- ollama.chat con mensajes; stream=True para verlo escribir
- Con una API: clave en .env, pagas por token

### Archivos

- [`es/.env.example`](es/.env.example)
- [`es/.gitignore`](es/.gitignore)
- [`es/ask.py`](es/ask.py)
- [`es/chat.py`](es/chat.py)
- [`es/config.py`](es/config.py)
- [`es/stream_chat.py`](es/stream_chat.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python chat.py
```

Paquetes que usa: `uv add ollama python-dotenv`

Necesitas [Ollama](https://ollama.com) en marcha y el modelo descargado: `ollama pull gemma3:1b`, `ollama pull llama3.2:3b`, `ollama pull qwen3:1.7b`

Las claves van en un archivo `.env` que **no** se sube a Git (mira `.env.example` si lo hay).

### Reto

> Haz un chat en la terminal con memoria: guarda la lista de mensajes y envíala entera en cada turno.

**Solución** (se ve al principio del episodio 8.3):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el chat con memoria y su conversación real.

## English

**8.2 · LLMs from Python, for Free**

### What you'll learn

1. Models on your own computer with Ollama
2. Calling a model from Python, with streaming
3. Commercial APIs: keys, tokens and limits

### Cheat sheet

- Ollama: models on your computer, free and private
- ollama.chat with messages; stream=True to watch it type
- With an API: key in .env, you pay per token

### Files

- [`en/.env.example`](en/.env.example)
- [`en/.gitignore`](en/.gitignore)
- [`en/ask.py`](en/ask.py)
- [`en/chat.py`](en/chat.py)
- [`en/config.py`](en/config.py)
- [`en/stream_chat.py`](en/stream_chat.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python chat.py
```

Packages it uses: `uv add ollama python-dotenv`

You need [Ollama](https://ollama.com) running and the model downloaded: `ollama pull gemma3:1b`, `ollama pull llama3.2:3b`, `ollama pull qwen3:1.7b`

Keys go in a `.env` file that is **never** committed to Git (see `.env.example` if there is one).

### Challenge

> Build a terminal chat with memory: keep the list of messages and send the whole thing every turn.

**Solution** (shown at the start of episode 8.3):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
