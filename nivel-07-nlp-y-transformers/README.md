# Nivel 7 · NLP y Transformers / Level 7 · NLP and Transformers

[← Python para IA / Python for AI](../README.md)

**Castellano.** Entender cómo una máquina trabaja con texto, de la bolsa de palabras a la arquitectura que hay detrás de los LLMs actuales. El proyecto del nivel es el **análisis de sentimiento de las reseñas** de CineBot (7.7).

**English.** Understand how a machine works with text, from bag of words to the architecture behind today's LLMs. The level project is CineBot's **review sentiment analysis** (7.7).

| Nº | Episodio | Episode |
|---|---|---|
| 7.1 | [Del texto a los números](07.01-del-texto-a-los-numeros/README.md) | [From Text to Numbers](07.01-del-texto-a-los-numeros/README.md#english) |
| 7.2 | [Embeddings](07.02-embeddings/README.md) | [Embeddings](07.02-embeddings/README.md#english) |
| 7.3 | [La atención, en la pizarra](07.03-la-atencion-en-la-pizarra/README.md) | [Attention on the Whiteboard](07.03-la-atencion-en-la-pizarra/README.md#english) |
| 7.4 | [La arquitectura Transformer](07.04-la-arquitectura-transformer/README.md) | [The Transformer Architecture](07.04-la-arquitectura-transformer/README.md#english) |
| 7.5 | [Hugging Face](07.05-hugging-face/README.md) | [Hugging Face](07.05-hugging-face/README.md#english) |
| 7.6 | [Fine-tuning](07.06-fine-tuning/README.md) | [Fine-Tuning](07.06-fine-tuning/README.md#english) |
| 7.7 | [Proyecto: sentimiento de reseñas](07.07-proyecto-sentimiento-de-resenas/README.md) | [Project: Review Sentiment](07.07-proyecto-sentimiento-de-resenas/README.md#english) |

## CineBot al final del nivel / CineBot at the end of the level

[`cinebot/es/`](cinebot/es) y [`cinebot/en/`](cinebot/en): el proyecto `cinebot` tal como queda al terminar el episodio 7.7 (código, tests y `pyproject.toml`; sin datos, modelos entrenados ni `uv.lock`). Para usarlo: copia la carpeta, copia los CSV de [`datos/`](../datos) a `data/` y ejecuta `uv sync`.

The `cinebot` project as it stands after episode 7.7 (code, tests and `pyproject.toml`; no data, trained models or `uv.lock`). To use it: copy the folder, copy the CSV files from [`datos/`](../datos) into `data/` and run `uv sync`.
