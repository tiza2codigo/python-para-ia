# CineBot

A movie assistant that recommends films, reads reviews
and answers with its sources. Final project of the Python for AI course.

![CineBot answering in the web app](docs/demo.png)

## What it does

- Predicts a movie's rating and recommends similar ones.
- Guesses a movie's genre from its poster.
- Reads the reviews and tells you whether people liked it.
- Answers questions with RAG and tools, and cites its movie cards.

## Architecture

    data → models → assistant → API → web app

## Try it

    uv sync --extra ai
    uv run python scripts/index.py
    uv run cinebot chat
    docker compose up

## What I learned

- Measure before optimizing: the slow part was the model.
- Honest metrics beat a 99% score.

## Limitations

- The catalog is synthetic: 5,000 made-up movies.
- Sarcasm still fools the sentiment model.
