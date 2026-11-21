# 8.9 · Evaluar y usar la IA con responsabilidad / Evaluating and Using AI Responsibly

[Castellano](#castellano) · [English](#english) · [← IA generativa y LLMs / Generative AI and LLMs](../README.md)

## Castellano

**8.9 · Evaluar y usar la IA con responsabilidad**

### Qué aprenderás

1. Evaluar respuestas con una batería de pruebas
2. Alucinaciones, sesgos e inyección de prompts
3. Privacidad y el Reglamento europeo de IA

### Chuleta

- Evalúa con preguntas fijas y comprobaciones automáticas
- Suena seguro no es lo mismo que es correcto
- Lo que viene de fuera es texto, no órdenes

### Archivos

- [`es/build_index.py`](es/build_index.py)
- [`es/injection.py`](es/injection.py)
- [`es/rag.py`](es/rag.py)
- [`es/speed.py`](es/speed.py)
- [`es/test_cinebot.py`](es/test_cinebot.py)
- [`es/fragmentos.md`](es/fragmentos.md) · trozos de código que solo se ven en parte
- [`es/terminal.md`](es/terminal.md) · órdenes y salidas reales de la terminal

### Cómo ejecutarlo

Los programas se ejecutan dentro del proyecto `cinebot` de uv (el del episodio 0.4), copiándolos a su carpeta:

```bash
uv run python speed.py
```

Paquetes que usa: `uv add chromadb ollama pandas pytest sentence-transformers`

Usa los datos sintéticos del curso: copia los CSV de [`datos/es/`](../../datos/es) a la carpeta `data/` de tu proyecto.

Necesitas [Ollama](https://ollama.com) en marcha y el modelo descargado: `ollama pull qwen3:1.7b`

### Reto

> Añade a tu batería tres preguntas trampa sobre películas que no existen en el catálogo y comprueba que CineBot dice que no las conoce.

**Solución** (se ve al principio del episodio 8.10):

- [`reto/es/test_cinebot.py`](reto/es/test_cinebot.py)
- [`reto/es/terminal.md`](reto/es/terminal.md) · órdenes y salidas reales de la terminal

*Cómo se resuelve:* las tres preguntas trampa en la batería y su resultado real.

## English

**8.9 · Evaluating and Using AI Responsibly**

### What you'll learn

1. Evaluating answers with a test suite
2. Hallucinations, bias and prompt injection
3. Privacy and the EU AI Act

### Cheat sheet

- Evaluate with fixed questions and automatic checks
- Sounding sure is not the same as being right
- Outside text is data, not orders

### Files

- [`en/build_index.py`](en/build_index.py)
- [`en/injection.py`](en/injection.py)
- [`en/rag.py`](en/rag.py)
- [`en/speed.py`](en/speed.py)
- [`en/test_cinebot.py`](en/test_cinebot.py)
- [`en/fragments.md`](en/fragments.md) · code that is only partly shown
- [`en/terminal.md`](en/terminal.md) · commands and real terminal output

### How to run it

Run the programs inside the `cinebot` uv project (the one from episode 0.4), after copying them into its folder:

```bash
uv run python speed.py
```

Packages it uses: `uv add chromadb ollama pandas pytest sentence-transformers`

It uses the course's synthetic data: copy the CSV files from [`datos/en/`](../../datos/en) into your project's `data/` folder.

You need [Ollama](https://ollama.com) running and the model downloaded: `ollama pull qwen3:1.7b`

### Challenge

> Add three trick questions to your test suite about movies that aren't in the catalog, and check that CineBot says it doesn't know them.

**Solution** (shown at the start of episode 8.10):

- [`reto/en/test_cinebot.py`](reto/en/test_cinebot.py)
- [`reto/en/terminal.md`](reto/en/terminal.md) · commands and real terminal output
