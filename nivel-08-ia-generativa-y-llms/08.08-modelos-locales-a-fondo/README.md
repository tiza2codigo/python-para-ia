# 8.8 · Modelos locales a fondo / Local Models in Depth

[Castellano](#castellano) · [English](#english) · [← IA generativa y LLMs / Generative AI and LLMs](../README.md)

## Castellano

**8.8 · Modelos locales a fondo**

### Qué aprenderás

1. Elegir un modelo de pesos abiertos
2. Tamaño y cuantización
3. Velocidad: tokens por segundo

### Chuleta

- Memoria ≈ parámetros × bytes + contexto
- Cuantizar a 4 bits: ¼ de memoria
- Velocidad: mídela en tu equipo

### Archivos

- [`es/agent.py`](es/agent.py)
- [`es/compare.py`](es/compare.py)
- [`es/memory.py`](es/memory.py)
- [`es/tools.py`](es/tools.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python tools.py
```

Paquetes que usa: `uv add ollama pandas`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

Necesitas [Ollama](https://ollama.com) en marcha y el modelo descargado: `ollama pull gemma3:1b`, `ollama pull llama3.2:3b`, `ollama pull qwen3:1.7b`

### Reto

> Mide los tokens por segundo de tu modelo en la CPU (con la opción num_gpu: 0) y en la GPU.

**Solución** (se ve al principio del episodio 8.9):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* tokens por segundo en CPU y en GPU, con los valores reales.

## English

**8.8 · Local Models in Depth**

### What you'll learn

1. Choosing an open-weights model
2. Size and quantization
3. Speed: tokens per second

### Cheat sheet

- Memory ≈ parameters × bytes + context
- 4-bit quantization: ¼ of the memory
- Speed: measure it on your machine

### Files

- [`en/agent.py`](en/agent.py)
- [`en/compare.py`](en/compare.py)
- [`en/memory.py`](en/memory.py)
- [`en/tools.py`](en/tools.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python tools.py
```

Packages it uses: `uv add ollama pandas`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

You need [Ollama](https://ollama.com) running and the model downloaded: `ollama pull gemma3:1b`, `ollama pull llama3.2:3b`, `ollama pull qwen3:1.7b`

### Challenge

> Measure your model's tokens per second on the CPU (with the option num_gpu: 0) and on the GPU.

**Solution** (shown at the start of episode 8.9):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
