# 8.10 · Proyecto: asistente CineBot / Project: CineBot Assistant

[Castellano](#castellano) · [English](#english) · [← IA generativa y LLMs / Generative AI and LLMs](../README.md)

## Castellano

**8.10 · Proyecto: asistente CineBot**

### Qué aprenderás

1. Un chat con RAG, herramientas y memoria
2. Unir las piezas de los niveles 5 a 8
3. Probarlo como se prueba un producto

### Chuleta

- Buenos prompts y salidas estructuradas
- RAG y herramientas: responde con tus datos
- Evaluar siempre, con preguntas trampa

### Archivos

- [`es/index.py`](es/index.py)
- [`es/src/cinebot/assistant.py`](es/src/cinebot/assistant.py)
- [`es/src/cinebot/cli.py`](es/src/cinebot/cli.py)
- [`es/src/cinebot/rag.py`](es/src/cinebot/rag.py)
- [`es/src/cinebot/tools.py`](es/src/cinebot/tools.py)
- [`es/test_cinebot.py`](es/test_cinebot.py)
- [`es/try_bot.py`](es/try_bot.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python try_bot.py
```

Paquetes que usa: `uv add chromadb ollama pandas pytest`

Necesitas [Ollama](https://ollama.com) en marcha y el modelo descargado: `ollama pull llama3.2:3b`, `ollama pull qwen3:1.7b`

### Reto

> Convierte el asistente en una función answer(question: str) -> str, sin input ni print, lista para usarla desde una web.

**Solución** (se ve al principio del episodio 9.1):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `answer(question) -> str` sin `input` ni `print`, con su test. La lógica, separada de la interfaz.

## English

**8.10 · Project: CineBot Assistant**

### What you'll learn

1. A chat with RAG, tools and memory
2. Joining the pieces from levels 5 to 8
3. Testing it the way you test a product

### Cheat sheet

- Good prompts and structured outputs
- RAG and tools: answer with your data
- Always evaluate, with trick questions

### Files

- [`en/index.py`](en/index.py)
- [`en/src/cinebot/assistant.py`](en/src/cinebot/assistant.py)
- [`en/src/cinebot/cli.py`](en/src/cinebot/cli.py)
- [`en/src/cinebot/rag.py`](en/src/cinebot/rag.py)
- [`en/src/cinebot/tools.py`](en/src/cinebot/tools.py)
- [`en/test_cinebot.py`](en/test_cinebot.py)
- [`en/try_bot.py`](en/try_bot.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python try_bot.py
```

Packages it uses: `uv add chromadb ollama pandas pytest`

You need [Ollama](https://ollama.com) running and the model downloaded: `ollama pull llama3.2:3b`, `ollama pull qwen3:1.7b`

### Challenge

> Turn the assistant into a function answer(question: str) -> str, with no input or print, ready to use from a website.

**Solution** (shown at the start of episode 9.1):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
