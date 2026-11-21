# CineBot

A movie assistant: movie cards, recommendations, reviews and
answers about a catalog of 5,000 movies.

## Architecture

```mermaid
flowchart TB
    subgraph interface [Interface]
        web[Website · Streamlit]
    end
    subgraph services [Services]
        api[API · FastAPI] --> bot[Assistant: RAG and tools]
    end
    subgraph models [Models]
        llm[LLM · Ollama]
        ml[Rating, recommender and tastes]
        vis[Poster genre]
        sen[Sentiment]
    end
    subgraph data [Data]
        cat[(Catalog and synopses)]
        rev[(Reviews)]
        pos[(Posters)]
        idx[(Card index)]
    end
    web --> api
    services --> models --> data
```

## Installation

With uv and Python 3.12, in the project folder:

```bash
uv sync                         # API, recommender and light mode
uv sync --extra ai              # + assistant, posters and sentiment
ollama pull llama3.2:3b         # the local LLM
uv run python scripts/index.py  # the card index, once
```

## Usage

```bash
uv run uvicorn cinebot.api:app            # the API: localhost:8000/docs
uv run --group web streamlit run app.py   # the website: localhost:8501
docker compose up --build                 # both, in containers
```

Without the `ai` extra, start the API with `CINEBOT_MODE=light`.

## Version 1

- [ ] A movie's card
- [ ] Similar movies you'll like
- [ ] What people think
- [ ] Questions in plain language
- [ ] A public demo, nothing to install

## After version 1

- User accounts
- Mobile app
- More languages
