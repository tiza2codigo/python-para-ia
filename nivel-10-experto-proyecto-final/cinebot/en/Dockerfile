FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.13.9 /uv /bin/uv
WORKDIR /app

# 1. Dependencies: they rarely change, so they go first
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project

# 2. Code and its data: they change often, so they go last
COPY src ./src
COPY data/movies.csv data/leo_likes.csv data/review_sentiment.csv ./data/
COPY models/leo.joblib ./models/
RUN uv sync --locked --no-dev

ENV PATH="/app/.venv/bin:$PATH"
ENV CINEBOT_MODE=light
EXPOSE 8000
CMD ["uvicorn", "cinebot.api:app", "--host", "0.0.0.0", "--port", "8000"]
