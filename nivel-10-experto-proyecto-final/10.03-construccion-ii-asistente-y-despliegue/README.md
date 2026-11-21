# 10.3 · Construcción II: asistente y despliegue / Build II: Assistant and Deployment

[Castellano](#castellano) · [English](#english) · [← Experto: proyecto final / Expert: Final Project](../README.md)

## Castellano

**10.3 · Construcción II: asistente y despliegue**

### Qué aprenderás

1. El agente con RAG y herramientas
2. La API y la web finales
3. El despliegue: local frente a nube

### Chuleta

- Lo fiable, el programa; el modelo redacta
- Una ficha, tres puertas: chat, API y web
- Local completo, nube ligera: dilo claro

### Archivos

- [`es/.gitignore`](es/.gitignore)
- [`es/scripts/try_chat.py`](es/scripts/try_chat.py)
- [`es/scripts/try_known.py`](es/scripts/try_known.py)
- [`es/src/cinebot/api.py`](es/src/cinebot/api.py)
- [`es/src/cinebot/assistant.py`](es/src/cinebot/assistant.py)
- [`es/src/cinebot/card.py`](es/src/cinebot/card.py)
- [`es/src/cinebot/light.py`](es/src/cinebot/light.py)
- [`es/src/cinebot/services.py`](es/src/cinebot/services.py)
- [`es/src/cinebot/tools.py`](es/src/cinebot/tools.py)
- [`es/streamlit_app.py`](es/streamlit_app.py)
- [`es/tests/test_api.py`](es/tests/test_api.py)
- [`es/tests/test_v1.py`](es/tests/test_v1.py)
- [`es/README.md`](es/README.md)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python streamlit_app.py
```

Paquetes que usa: `uv add fastapi httpx joblib ollama pandas pydantic pytest streamlit`

Los carteles están en [`datos/carteles/`](../../datos/carteles).

Necesitas [Ollama](https://ollama.com) en marcha y el modelo descargado: `ollama pull llama3.2:3b`

Las claves van en un archivo `.env` que **no** se sube a Git (mira `.env.example` si lo hay).

### Reto

> Mide qué parte de CineBot es la más lenta cuando respondes una pregunta.

**Solución** (se ve al principio del episodio 10.4):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* los tiempos por paso, con la tabla real.

## English

**10.3 · Build II: Assistant and Deployment**

### What you'll learn

1. The agent with RAG and tools
2. The final API and website
3. Deployment: local versus cloud

### Cheat sheet

- The program does the reliable part
- One card, three doors: chat, API, web
- Full local, light cloud: say so clearly

### Files

- [`en/.gitignore`](en/.gitignore)
- [`en/scripts/try_chat.py`](en/scripts/try_chat.py)
- [`en/scripts/try_known.py`](en/scripts/try_known.py)
- [`en/src/cinebot/api.py`](en/src/cinebot/api.py)
- [`en/src/cinebot/assistant.py`](en/src/cinebot/assistant.py)
- [`en/src/cinebot/card.py`](en/src/cinebot/card.py)
- [`en/src/cinebot/light.py`](en/src/cinebot/light.py)
- [`en/src/cinebot/services.py`](en/src/cinebot/services.py)
- [`en/src/cinebot/tools.py`](en/src/cinebot/tools.py)
- [`en/streamlit_app.py`](en/streamlit_app.py)
- [`en/tests/test_api.py`](en/tests/test_api.py)
- [`en/tests/test_v1.py`](en/tests/test_v1.py)
- [`en/README.md`](en/README.md)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python streamlit_app.py
```

Packages it uses: `uv add fastapi httpx joblib ollama pandas pydantic pytest streamlit`

The posters are in [`datos/carteles/`](../../datos/carteles).

You need [Ollama](https://ollama.com) running and the model downloaded: `ollama pull llama3.2:3b`

Keys go in a `.env` file that is **never** committed to Git (see `.env.example` if there is one).

### Challenge

> Measure which part of CineBot is the slowest when it answers a question.

**Solution** (shown at the start of episode 10.4):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
