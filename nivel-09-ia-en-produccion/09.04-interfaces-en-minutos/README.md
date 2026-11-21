# 9.4 · Interfaces en minutos / Interfaces in Minutes

[Castellano](#castellano) · [English](#english) · [← IA en producción / AI in Production](../README.md)

## Castellano

**9.4 · Interfaces en minutos**

### Qué aprenderás

1. Streamlit: una web en un script
2. Gradio: una demo en pocas líneas
3. Una web que habla con tu API

### Chuleta

- Streamlit vuelve a ejecutar el script en cada clic
- Gradio: una función con entradas y salidas
- La web pregunta; la API y el modelo trabajan

### Archivos

- [`es/api.py`](es/api.py)
- [`es/app.py`](es/app.py)
- [`es/gradio_app.py`](es/gradio_app.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python api.py
```

Paquetes que usa: `uv add fastapi gradio httpx pydantic streamlit`

Las claves van en un archivo `.env` que **no** se sube a Git (mira `.env.example` si lo hay).

### Reto

> Añade a la web de Streamlit un control deslizante para la nota mínima de las recomendaciones.

La solución se ve al principio del episodio 9.5.

*Cómo se resuelve:* el control deslizante, con la web real.

## English

**9.4 · Interfaces in Minutes**

### What you'll learn

1. Streamlit: a website in one script
2. Gradio: a demo in a few lines
3. A website that talks to your API

### Cheat sheet

- Streamlit reruns the script on every click
- Gradio: a function with inputs and outputs
- The website asks; the API and model do the work

### Files

- [`en/api.py`](en/api.py)
- [`en/app.py`](en/app.py)
- [`en/gradio_app.py`](en/gradio_app.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python api.py
```

Packages it uses: `uv add fastapi gradio httpx pydantic streamlit`

Keys go in a `.env` file that is **never** committed to Git (see `.env.example` if there is one).

### Challenge

> Add a slider to the Streamlit site for the minimum rating of the recommendations.

The solution is shown at the start of episode 9.5.
