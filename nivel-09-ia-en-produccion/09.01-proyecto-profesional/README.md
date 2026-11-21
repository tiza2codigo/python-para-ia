# 9.1 · Proyecto profesional / Professional Project Setup

[Castellano](#castellano) · [English](#english) · [← IA en producción / AI in Production](../README.md)

## Castellano

**9.1 · Proyecto profesional**

### Qué aprenderás

1. Una estructura de carpetas de empresa
2. Configuración y logging
3. Entornos reproducibles con uv.lock

### Chuleta

- Cada cosa en su sitio: src, tests, notebooks
- Configuración fuera del código, y logging
- uv.lock y uv sync: el mismo entorno

### Archivos

- [`es/.env.example`](es/.env.example)
- [`es/pyproject.toml`](es/pyproject.toml)
- [`es/src/cinebot/assistant.py`](es/src/cinebot/assistant.py)
- [`es/src/cinebot/cli.py`](es/src/cinebot/cli.py)
- [`es/src/cinebot/config.py`](es/src/cinebot/config.py)
- [`es/tests/test_assistant.py`](es/tests/test_assistant.py)
- [`es/README.md`](es/README.md)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python tests/test_assistant.py
```

Paquetes que usa: `uv add ollama pandas pydantic_settings`

Necesitas [Ollama](https://ollama.com) en marcha y el modelo descargado: `ollama pull llama3.2:3b`, `ollama pull qwen3:1.7b`

### Reto

> Haz que el nivel de logging se pueda cambiar con una variable de entorno, CINEBOT_LOG_LEVEL.

**Solución** (se ve al principio del episodio 9.2):

- [`reto/es/src/cinebot/cli.py`](reto/es/src/cinebot/cli.py)
- [`reto/es/src/cinebot/config.py`](reto/es/src/cinebot/config.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `CINEBOT_LOG_LEVEL`, con las dos ejecuciones reales.

## English

**9.1 · Professional Project Setup**

### What you'll learn

1. A company-style folder structure
2. Configuration and logging
3. Reproducible environments with uv.lock

### Cheat sheet

- A place for everything: src, tests, notebooks
- Configuration outside the code, and logging
- uv.lock and uv sync: the same environment

### Files

- [`en/.env.example`](en/.env.example)
- [`en/pyproject.toml`](en/pyproject.toml)
- [`en/src/cinebot/assistant.py`](en/src/cinebot/assistant.py)
- [`en/src/cinebot/cli.py`](en/src/cinebot/cli.py)
- [`en/src/cinebot/config.py`](en/src/cinebot/config.py)
- [`en/tests/test_assistant.py`](en/tests/test_assistant.py)
- [`en/README.md`](en/README.md)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python tests/test_assistant.py
```

Packages it uses: `uv add ollama pandas pydantic_settings`

You need [Ollama](https://ollama.com) running and the model downloaded: `ollama pull llama3.2:3b`, `ollama pull qwen3:1.7b`

### Challenge

> Make the logging level configurable with an environment variable, CINEBOT_LOG_LEVEL.

**Solution** (shown at the start of episode 9.2):

- [`reto/en/src/cinebot/cli.py`](reto/en/src/cinebot/cli.py)
- [`reto/en/src/cinebot/config.py`](reto/en/src/cinebot/config.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
