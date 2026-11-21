# 9.6 · Despliegue y monitorización / Deployment and Monitoring

[Castellano](#castellano) · [English](#english) · [← IA en producción / AI in Production](../README.md)

## Castellano

**9.6 · Despliegue y monitorización**

### Qué aprenderás

1. Publicar CineBot con una URL pública
2. Secretos, logs y coste
3. La deriva del modelo

### Chuleta

- Un push a GitHub y la app se actualiza
- Secretos en el panel; logs sin datos personales
- El mundo cambia: vigila entradas y métricas

### Archivos

- [`es/.gitignore`](es/.gitignore)
- [`es/Dockerfile`](es/Dockerfile)
- [`es/Dockerfile.web`](es/Dockerfile.web)
- [`es/compose.yaml`](es/compose.yaml)
- [`es/pyproject.toml`](es/pyproject.toml)
- [`es/streamlit_app.py`](es/streamlit_app.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python streamlit_app.py
```

Paquetes que usa: `uv add streamlit`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

Los carteles están en [`datos/carteles/`](../../datos/carteles).

### Reto

> Registra en los logs la distribución de géneros que piden los usuarios cada día.

**Solución** (se ve al principio del episodio 9.7):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* el registro de géneros por día.

## English

**9.6 · Deployment and Monitoring**

### What you'll learn

1. Publish CineBot at a public URL
2. Secrets, logs and cost
3. Model drift

### Cheat sheet

- One push to GitHub updates the app
- Secrets in the dashboard; no personal data in logs
- The world changes: watch inputs and metrics

### Files

- [`en/.gitignore`](en/.gitignore)
- [`en/Dockerfile`](en/Dockerfile)
- [`en/Dockerfile.web`](en/Dockerfile.web)
- [`en/compose.yaml`](en/compose.yaml)
- [`en/pyproject.toml`](en/pyproject.toml)
- [`en/streamlit_app.py`](en/streamlit_app.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python streamlit_app.py
```

Packages it uses: `uv add streamlit`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

The posters are in [`datos/carteles/`](../../datos/carteles).

### Challenge

> Log the distribution of genres your users ask for, day by day.

**Solution** (shown at the start of episode 9.7):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
