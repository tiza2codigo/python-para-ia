# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `piezas_movie`

```python
class Movie(BaseModel):
    movie_id: int
    title: str
    year: int
    genre: str
    rating: float
```

## `piezas_ask`

```python
@app.post("/ask")
def ask(request: Question) -> Answer:
    bot = Assistant()
    bot.messages = request.history
    reply = bot.ask(request.question)
    return Answer(answer=reply, sources=bot.sources)
```

## `piezas_imp_v3`

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from cinebot.assistant import Assistant
from cinebot.data import load_catalog
from cinebot.ml import Recommender
```

## `src/cinebot/api.py` · `api_v1`

```python
"""La API web de CineBot."""
from fastapi import FastAPI

app = FastAPI(title="CineBot")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
```

## `src/cinebot/api.py` · `api_v2`

```python
"""La API web de CineBot."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from cinebot.data import load_catalog

app = FastAPI(title="CineBot")


class Movie(BaseModel):
    movie_id: int
    title: str
    year: int
    genre: str
    rating: float


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/movies/{movie_id}")
def get_movie(movie_id: int) -> Movie:
    catalog = load_catalog()
    found = catalog[catalog["movie_id"] == movie_id]
    if found.empty:
        raise HTTPException(status_code=404, detail="Película no encontrada")
    return found.to_dict("records")[0]
```

## `src/cinebot/api.py` · `api_v3`

```python
"""La API web de CineBot."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from cinebot.assistant import Assistant
from cinebot.data import load_catalog
from cinebot.ml import Recommender

app = FastAPI(title="CineBot")


class Movie(BaseModel):
    movie_id: int
    title: str
    year: int
    genre: str
    rating: float


class Recommendation(Movie):
    like: float


class RecommendRequest(BaseModel):
    title: str
    k: int = Field(default=5, ge=1, le=10)


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=500)
    history: list[dict] = []


class Answer(BaseModel):
    answer: str
    sources: list[str]


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/movies/{movie_id}")
def get_movie(movie_id: int) -> Movie:
    catalog = load_catalog()
    found = catalog[catalog["movie_id"] == movie_id]
    if found.empty:
        raise HTTPException(status_code=404, detail="Película no encontrada")
    return found.to_dict("records")[0]


@app.get("/titles")
def titles() -> list[str]:
    return sorted(load_catalog()["title"])


@app.post("/recommend")
def recommend_movies(request: RecommendRequest) -> list[Recommendation]:
    recommender = Recommender()
    try:
        movies = recommender.recommend(request.title, request.k)
    except KeyError:
        raise HTTPException(status_code=404, detail="Película no encontrada")
    return movies.to_dict("records")


@app.post("/ask")
def ask(request: Question) -> Answer:
    bot = Assistant()
    bot.messages = request.history
    reply = bot.ask(request.question)
    return Answer(answer=reply, sources=bot.sources)
```

## `try_api.py` · `prueba1`

```python
import httpx

api = httpx.Client(base_url="http://127.0.0.1:8000")
response = api.get("/health")
print(response.status_code, response.json())
```

## `try_api.py` · `prueba2`

```python
import httpx

api = httpx.Client(base_url="http://127.0.0.1:8000")
for path in ["/movies/42", "/movies/99999", "/movies/abc"]:
    response = api.get(path)
    print(response.status_code, response.json())
```

## `try_api.py` · `prueba4`

```python
import httpx

api = httpx.Client(base_url="http://127.0.0.1:8000")
question = {"question": "¿Me recomiendas una comedia con buena nota?"}
response = api.post("/ask", json=question, timeout=60)
print(response.status_code, response.json())
print(f"{response.elapsed.total_seconds():.1f} s")
```

## `api.py` · `piezas_health`

```python
@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
```
