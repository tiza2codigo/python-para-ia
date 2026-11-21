"""La API web de CineBot."""
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from cinebot.assistant import Assistant
from cinebot.data import load_catalog
from cinebot.ml import Recommender

state = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    state["catalog"] = load_catalog()
    state["recommender"] = Recommender()
    yield
    state.clear()


app = FastAPI(title="CineBot", lifespan=lifespan)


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
    catalog = state["catalog"]
    found = catalog[catalog["movie_id"] == movie_id]
    if found.empty:
        raise HTTPException(status_code=404, detail="Película no encontrada")
    return found.to_dict("records")[0]


@app.get("/titles")
def titles() -> list[str]:
    return sorted(state["catalog"]["title"])


@app.post("/recommend")
def recommend_movies(request: RecommendRequest) -> list[Recommendation]:
    recommender = state["recommender"]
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
