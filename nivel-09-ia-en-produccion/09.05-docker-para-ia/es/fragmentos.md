# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `pyproject.toml` · `pyproject`

```toml
[project]
name = "cinebot"
version = "0.1.0"
description = "CineBot, el asistente de cine del curso"
requires-python = ">=3.12"
dependencies = [
    "fastapi>=0.165.0",
    "numpy>=2.5.5",
    "pandas>=3.1.1",
    "pydantic-settings>=2.16.3",
    "scikit-learn>=1.9.1",
    "uvicorn>=0.54.0",
]

[project.optional-dependencies]
ai = [
    "chromadb>=1.5.9",
    "ollama>=0.6.3",
    "sentence-transformers>=6.3.0",
    "torch>=2.15.0",
    "torchvision>=0.29.2",
    "transformers>=5.23.0",
]

[project.scripts]
cinebot = "cinebot.cli:main"

[build-system]
requires = ["uv_build>=0.13.9,<0.14.0"]
build-backend = "uv_build"

[dependency-groups]
dev = [
    "httpx>=0.28.1",
    "pytest>=9.2.0",
    "ruff>=0.17.6",
]
web = [
    "httpx>=0.28.1",
    "streamlit>=1.67.0",
]
```

## `src/cinebot/light.py` · `light`

```python
"""Modo ligero de CineBot: responde con el catálogo y el recomendador, sin LLM."""
from cinebot.data import load_catalog
from cinebot.ml import recommend

CATALOG = load_catalog()


def quote(titles) -> str:
    return ", ".join(f"«{title}»" for title in titles)


def answer(question: str) -> str:
    text = question.lower()
    titles = [t for t in CATALOG["title"] if t.lower() in text]
    if titles:
        title = max(titles, key=len)
        if "parecid" in text:
            return "Te gustarán: " + quote(recommend(title, k=3)["title"])
        movie = CATALOG[CATALOG["title"] == title].iloc[0]
        return f"«{title}» ({movie.year}) · {movie.genre} · nota {movie.rating}"
    for genre in CATALOG["genre"].unique():
        if genre.lower() in text:
            best = CATALOG[CATALOG["genre"] == genre].nlargest(3, "rating")
            return f"Lo mejor de {genre.lower()}: " + quote(best["title"])
    return "Solo sé de títulos y géneros. Prueba con: lo mejor de terror."
```
