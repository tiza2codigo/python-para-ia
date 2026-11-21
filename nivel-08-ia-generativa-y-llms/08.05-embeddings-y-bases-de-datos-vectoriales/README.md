# 8.5 · Embeddings y bases de datos vectoriales / Embeddings and Vector Databases

[Castellano](#castellano) · [English](#english) · [← IA generativa y LLMs / Generative AI and LLMs](../README.md)

## Castellano

**8.5 · Embeddings y bases de datos vectoriales**

### Qué aprenderás

1. Embeddings de textos: repaso del 7.2
2. Búsqueda semántica
3. Bases de datos vectoriales: Chroma y pgvector

### Chuleta

- Un texto, un vector: cerca quiere decir parecido
- Buscar es encontrar los vectores más cercanos
- Chroma o pgvector indexan, filtran y buscan rápido

### Archivos

- [`es/filters.py`](es/filters.py)
- [`es/index.py`](es/index.py)
- [`es/keywords.py`](es/keywords.py)
- [`es/search.py`](es/search.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python index.py
```

Paquetes que usa: `uv add chromadb pandas`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

### Reto

> Indexa también las reseñas escritas y busca «actuaciones flojas».

**Solución** (se ve al principio del episodio 8.6):

- [`reto/es/reviews.py`](reto/es/reviews.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* la colección de reseñas y la búsqueda real.

## English

**8.5 · Embeddings and Vector Databases**

### What you'll learn

1. Text embeddings: a 7.2 refresher
2. Semantic search
3. Vector databases: Chroma and pgvector

### Cheat sheet

- One text, one vector: close means similar
- Searching means finding the nearest vectors
- Chroma or pgvector index, filter and search fast

### Files

- [`en/filters.py`](en/filters.py)
- [`en/index.py`](en/index.py)
- [`en/keywords.py`](en/keywords.py)
- [`en/search.py`](en/search.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python index.py
```

Packages it uses: `uv add chromadb pandas`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

### Challenge

> Index the written reviews too, and search for “weak performances.”

**Solution** (shown at the start of episode 8.6):

- [`reto/en/reviews.py`](reto/en/reviews.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
