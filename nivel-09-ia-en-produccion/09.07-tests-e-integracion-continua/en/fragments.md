# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `README.md` · `insignia`

```markdown
# CineBot

[![CI](https://github.com/tiza2codigo/cinebot/actions/workflows/ci.yml/badge.svg)](https://github.com/tiza2codigo/cinebot/actions/workflows/ci.yml)

El asistente de cine del curso Python para IA: catálogo, recomendaciones y una API.

```
uv sync
uv run pytest
uv run uvicorn cinebot.api:app
```
```

## `.github/workflows/ci.yml` · `ci`

```yaml
name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v10.4.0
      - run: uv sync --locked
      - run: uv run ruff check
      - run: uv run pytest
```

## `tests/test_api.py` · `test_api_v1`

```python
import pytest
from fastapi.testclient import TestClient

from cinebot.api import app


@pytest.fixture
def client():
    with TestClient(app) as client:
        yield client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["mode"] == "light"


def test_unknown_movie(client):
    assert client.get("/movies/99999").status_code == 404


def test_bad_request(client):
    body = {"k": 3, "title_typo": "The Cold Shadow"}
    assert client.post("/recommend", json=body).status_code == 422
```
