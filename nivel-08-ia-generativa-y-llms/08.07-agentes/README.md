# 8.7 · Agentes / Agents

[Castellano](#castellano) · [English](#english) · [← IA generativa y LLMs / Generative AI and LLMs](../README.md)

## Castellano

**8.7 · Agentes**

### Qué aprenderás

1. El bucle: percibir, decidir y actuar
2. Herramientas, memoria y MCP
3. Límites y supervisión humana

### Chuleta

- Un agente es un LLM en un bucle con herramientas
- Su memoria son los mensajes; MCP, el enchufe universal
- Límites de pasos, de herramientas y confirmación humana

### Archivos

- [`es/agent.py`](es/agent.py)
- [`es/booking.py`](es/booking.py)
- [`es/rag.py`](es/rag.py)
- [`es/tools.py`](es/tools.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python rag.py
```

Paquetes que usa: `uv add chromadb ollama pandas`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

Necesitas [Ollama](https://ollama.com) en marcha y el modelo descargado: `ollama pull qwen3:1.7b`

### Reto

> Limita tu agente a 5 pasos y que, si no termina, explique hasta dónde llegó.

**Solución** (se ve al principio del episodio 8.8):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el límite de 5 pasos y el resumen final, con la salida real.

## English

**8.7 · Agents**

### What you'll learn

1. The loop: perceive, decide, act
2. Tools, memory and MCP
3. Limits and human oversight

### Cheat sheet

- An agent is an LLM in a loop with tools
- Its memory is the messages; MCP is the universal plug
- Limit the steps and the tools, and ask a human

### Files

- [`en/agent.py`](en/agent.py)
- [`en/booking.py`](en/booking.py)
- [`en/rag.py`](en/rag.py)
- [`en/tools.py`](en/tools.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python rag.py
```

Packages it uses: `uv add chromadb ollama pandas`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

You need [Ollama](https://ollama.com) running and the model downloaded: `ollama pull qwen3:1.7b`

### Challenge

> Limit your agent to 5 steps and, if it doesn't finish, have it explain how far it got.

**Solution** (shown at the start of episode 8.8):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
