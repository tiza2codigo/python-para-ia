# 9.5 · Docker para IA / Docker for AI

[Castellano](#castellano) · [English](#english) · [← IA en producción / AI in Production](../README.md)

## Castellano

**9.5 · Docker para IA**

### Qué aprenderás

1. Imágenes y contenedores
2. Un Dockerfile para Python con uv
3. docker compose: la API y la web

### Chuleta

- Imagen = receta; contenedor = plato
- Dependencias abajo, código arriba
- compose arranca la API y la web

### Archivos

- [`es/.dockerignore`](es/.dockerignore)
- [`es/Dockerfile`](es/Dockerfile)
- [`es/Dockerfile.big`](es/Dockerfile.big)
- [`es/Dockerfile.multi`](es/Dockerfile.multi)
- [`es/Dockerfile.web`](es/Dockerfile.web)
- [`es/app.py`](es/app.py)
- [`es/compose.yaml`](es/compose.yaml)
- [`es/pyproject.toml`](es/pyproject.toml)
- [`es/src/cinebot/api.py`](es/src/cinebot/api.py)
- [`es/src/cinebot/config.py`](es/src/cinebot/config.py)
- [`es/src/cinebot/light.py`](es/src/cinebot/light.py)
- [`es/try_api.py`](es/try_api.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python app.py
```

Paquetes que usa: `uv add fastapi httpx pydantic pydantic_settings streamlit`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

Los carteles están en [`datos/carteles/`](../../datos/carteles).

Las claves van en un archivo `.env` que **no** se sube a Git (mira `.env.example` si lo hay).

### Reto

> Pasa la configuración del contenedor por variables de entorno en compose.yaml, sin claves dentro de la imagen.

**Solución** (se ve al principio del episodio 9.6):

- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* las variables de entorno en `compose.yaml`.

## English

**9.5 · Docker for AI**

### What you'll learn

1. Images and containers
2. A Dockerfile for Python with uv
3. docker compose: the API and the website

### Cheat sheet

- Image = recipe; container = dish
- Dependencies first, code last
- compose starts the API and the website

### Files

- [`en/.dockerignore`](en/.dockerignore)
- [`en/Dockerfile`](en/Dockerfile)
- [`en/Dockerfile.big`](en/Dockerfile.big)
- [`en/Dockerfile.multi`](en/Dockerfile.multi)
- [`en/Dockerfile.web`](en/Dockerfile.web)
- [`en/app.py`](en/app.py)
- [`en/compose.yaml`](en/compose.yaml)
- [`en/pyproject.toml`](en/pyproject.toml)
- [`en/src/cinebot/api.py`](en/src/cinebot/api.py)
- [`en/src/cinebot/config.py`](en/src/cinebot/config.py)
- [`en/src/cinebot/light.py`](en/src/cinebot/light.py)
- [`en/try_api.py`](en/try_api.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python app.py
```

Packages it uses: `uv add fastapi httpx pydantic pydantic_settings streamlit`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

The posters are in [`datos/carteles/`](../../datos/carteles).

Keys go in a `.env` file that is **never** committed to Git (see `.env.example` if there is one).

### Challenge

> Pass the container's configuration through environment variables in compose.yaml, with no keys inside the image.

**Solution** (shown at the start of episode 9.6):

- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
