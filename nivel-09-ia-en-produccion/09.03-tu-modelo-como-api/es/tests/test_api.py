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
    assert response.json() == {"status": "ok"}


def test_unknown_movie(client):
    response = client.get("/movies/99999")
    assert response.status_code == 404


def test_bad_request(client):
    body = {"title": "La sombra fría", "k": 50}
    response = client.post("/recommend", json=body)
    assert response.status_code == 422
