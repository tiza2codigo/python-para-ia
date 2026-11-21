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
