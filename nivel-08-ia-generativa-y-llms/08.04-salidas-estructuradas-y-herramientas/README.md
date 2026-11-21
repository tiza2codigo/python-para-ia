# 8.4 · Salidas estructuradas y herramientas / Structured Outputs and Tools

[Castellano](#castellano) · [English](#english) · [← IA generativa y LLMs / Generative AI and LLMs](../README.md)

## Castellano

**8.4 · Salidas estructuradas y herramientas**

### Qué aprenderás

1. JSON con esquema y Pydantic
2. El uso de herramientas (function calling)
3. Que el LLM consulte el catálogo de CineBot

### Chuleta

- Pydantic define la forma; format la impone
- Herramientas: el modelo pide, tu programa ejecuta
- El docstring es lo que el modelo lee

### Archivos

- [`es/cinebot_tools.py`](es/cinebot_tools.py)
- [`es/extract.py`](es/extract.py)
- [`es/structured.py`](es/structured.py)
- [`es/structured_v1.py`](es/structured_v1.py)
- [`es/tools.py`](es/tools.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python extract.py
```

Paquetes que usa: `uv add ollama pandas pydantic`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

Necesitas [Ollama](https://ollama.com) en marcha y el modelo descargado: `ollama pull qwen3:1.7b`

### Reto

> Haz que, si el modelo pide una herramienta que no existe o con argumentos mal puestos, tu programa le devuelva un mensaje de error en vez de romperse.

**Solución** (se ve al principio del episodio 8.5):

- [`reto/es/tools.py`](reto/es/tools.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el control de herramientas desconocidas, con su prueba real.

## English

**8.4 · Structured Outputs and Tools**

### What you'll learn

1. JSON with a schema, and Pydantic
2. Tool use (function calling)
3. Letting the LLM query CineBot's catalog

### Cheat sheet

- Pydantic shapes it; format enforces it
- Tools: the model asks, your program runs
- The docstring is what the model reads

### Files

- [`en/cinebot_tools.py`](en/cinebot_tools.py)
- [`en/extract.py`](en/extract.py)
- [`en/structured.py`](en/structured.py)
- [`en/structured_v1.py`](en/structured_v1.py)
- [`en/tools.py`](en/tools.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python extract.py
```

Packages it uses: `uv add ollama pandas pydantic`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

You need [Ollama](https://ollama.com) running and the model downloaded: `ollama pull qwen3:1.7b`

### Challenge

> Make it so that if the model asks for a tool that doesn't exist, or passes bad arguments, your program sends it back an error message instead of crashing.

**Solution** (shown at the start of episode 8.5):

- [`reto/en/tools.py`](reto/en/tools.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
