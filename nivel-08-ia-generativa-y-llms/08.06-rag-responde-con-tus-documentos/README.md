# 8.6 · RAG: responde con tus documentos / RAG: Answer with Your Documents

[Castellano](#castellano) · [English](#english) · [← IA generativa y LLMs / Generative AI and LLMs](../README.md)

## Castellano

**8.6 · RAG: responde con tus documentos**

### Qué aprenderás

1. Trocear, indexar, recuperar y generar
2. Citar las fuentes
3. Evitar que el modelo se invente cosas

### Chuleta

- RAG: busca en tus documentos y responde leyéndolos
- Trozos con sentido completo, y que citen su fuente
- «Si no está en el contexto, di que no lo sabes»

### Archivos

- [`es/ask.py`](es/ask.py)
- [`es/cards.py`](es/cards.py)
- [`es/check.py`](es/check.py)
- [`es/chunks.py`](es/chunks.py)
- [`es/rag.py`](es/rag.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python cards.py
```

Paquetes que usa: `uv add chromadb ollama pandas`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

Necesitas [Ollama](https://ollama.com) en marcha y el modelo descargado: `ollama pull qwen3:1.7b`

### Reto

> Haz que tu RAG devuelva, además de la respuesta, la lista de títulos que usó como fuente.

**Solución** (se ve al principio del episodio 8.7):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el RAG con fuentes, con su salida real.

## English

**8.6 · RAG: Answer with Your Documents**

### What you'll learn

1. Chunk, index, retrieve and generate
2. Citing your sources
3. Keeping the model from making things up

### Cheat sheet

- RAG: search your documents, answer by reading them
- Chunks that make sense alone, and cite their source
- “If it's not in the context, say you don't know”

### Files

- [`en/ask.py`](en/ask.py)
- [`en/cards.py`](en/cards.py)
- [`en/check.py`](en/check.py)
- [`en/chunks.py`](en/chunks.py)
- [`en/rag.py`](en/rag.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python cards.py
```

Packages it uses: `uv add chromadb ollama pandas the`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

You need [Ollama](https://ollama.com) running and the model downloaded: `ollama pull qwen3:1.7b`

### Challenge

> Make your RAG return, along with the answer, the list of titles it used as sources.

**Solution** (shown at the start of episode 8.7):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
