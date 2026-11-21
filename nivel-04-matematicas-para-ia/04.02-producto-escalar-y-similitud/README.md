# 4.2 · Producto escalar y similitud / Dot Product and Similarity

[Castellano](#castellano) · [English](#english) · [← Matemáticas para IA / Math for AI](../README.md)

## Castellano

**4.2 · Producto escalar y similitud**

### Qué aprenderás

1. El producto escalar
2. La norma y la similitud coseno
3. Por qué mueve recomendadores y embeddings

### Chuleta

- Producto escalar: multiplica y suma
- Coseno: producto escalar entre normas
- Mide la dirección: compara gustos y frases

### Archivos

- [`es/distance.py`](es/distance.py)
- [`es/dot.py`](es/dot.py)
- [`es/norm.py`](es/norm.py)
- [`es/recommend.py`](es/recommend.py)
- [`es/recommend_1.py`](es/recommend_1.py)
- [`es/similarity.py`](es/similarity.py)
- [`es/similarity_1.py`](es/similarity_1.py)
- [`es/similarity_2.py`](es/similarity_2.py)
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python norm.py
```

Paquetes que usa: `uv add numpy`

### Reto

> Escribe most_similar(title, k), que devuelva los k títulos más parecidos a uno dado sin incluirse a sí mismo.

**Solución** (se ve al principio del episodio 4.3):

- [`reto/es/similar.py`](reto/es/similar.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* `most_similar`, con dos ejemplos y su salida real.

## English

**4.2 · Dot Product and Similarity**

### What you'll learn

1. The dot product
2. The norm and cosine similarity
3. Why it powers recommenders and embeddings

### Cheat sheet

- Dot product: multiply, then add
- Cosine: dot product over the norms
- It compares direction: tastes, sentences

### Files

- [`en/distance.py`](en/distance.py)
- [`en/dot.py`](en/dot.py)
- [`en/norm.py`](en/norm.py)
- [`en/recommend.py`](en/recommend.py)
- [`en/recommend_1.py`](en/recommend_1.py)
- [`en/similarity.py`](en/similarity.py)
- [`en/similarity_1.py`](en/similarity_1.py)
- [`en/similarity_2.py`](en/similarity_2.py)
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python norm.py
```

Packages it uses: `uv add numpy`

### Challenge

> Write most_similar(title, k), which returns the k titles most similar to a given one, without including that title itself.

**Solution** (shown at the start of episode 4.3):

- [`reto/en/similar.py`](reto/en/similar.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
