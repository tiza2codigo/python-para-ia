# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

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
    body = {"k": 3, "title_typo": "La sombra fría"}
    assert client.post("/recommend", json=body).status_code == 422
```
