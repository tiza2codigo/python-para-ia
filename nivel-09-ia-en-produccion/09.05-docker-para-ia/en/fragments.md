# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `pyproject.toml` · `pyproject`

```toml
[project]
name = "cinebot"
version = "0.1.0"
description = "CineBot, the course's movie assistant"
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
"""CineBot's light mode: answers with the catalog and the recommender, no LLM."""
from cinebot.data import load_catalog
from cinebot.ml import recommend

CATALOG = load_catalog()


def quote(titles) -> str:
    return ", ".join(f'"{title}"' for title in titles)


def answer(question: str) -> str:
    text = question.lower()
    titles = [t for t in CATALOG["title"] if t.lower() in text]
    if titles:
        title = max(titles, key=len)
        if "similar" in text:
            return "You'll like: " + quote(recommend(title, k=3)["title"])
        movie = CATALOG[CATALOG["title"] == title].iloc[0]
        return f'"{title}" ({movie.year}) · {movie.genre} · rating {movie.rating}'
    for genre in CATALOG["genre"].unique():
        if genre.lower() in text:
            best = CATALOG[CATALOG["genre"] == genre].nlargest(3, "rating")
            return f"The best {genre.lower()} movies: " + quote(best["title"])
    return "I only know titles and genres. Try: the best horror movies."
```
