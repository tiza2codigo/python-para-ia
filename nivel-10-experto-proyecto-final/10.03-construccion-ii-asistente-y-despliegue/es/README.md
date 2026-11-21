# CineBot

Un asistente de cine: fichas, recomendaciones, opiniones y
respuestas sobre un catálogo de 5.000 películas.

## Arquitectura

```mermaid
flowchart TB
    subgraph interfaz [Interfaz]
        web[Web · Streamlit]
    end
    subgraph servicios [Servicios]
        api[API · FastAPI] --> bot[Asistente: RAG y herramientas]
    end
    subgraph modelos [Modelos]
        llm[LLM · Ollama]
        ml[Nota, recomendador y gustos]
        vis[Género del cartel]
        sen[Sentimiento]
    end
    subgraph datos [Datos]
        cat[(Catálogo y sinopsis)]
        rev[(Reseñas)]
        pos[(Carteles)]
        idx[(Índice de fichas)]
    end
    web --> api
    servicios --> modelos --> datos
```

## Instalación

Con uv y Python 3.12, en la carpeta del proyecto:

```bash
uv sync                         # API, recomendador y modo ligero
uv sync --extra ai              # + asistente, carteles y sentimiento
ollama pull llama3.2:3b         # el LLM local
uv run python scripts/index.py  # el índice de fichas, una vez
```

## Uso

```bash
uv run uvicorn cinebot.api:app            # la API: localhost:8000/docs
uv run --group web streamlit run app.py   # la web: localhost:8501
docker compose up --build                 # las dos, en contenedores
```

Sin el extra `ai`, arranca la API con `CINEBOT_MODE=light`.

## Versión 1

- [x] La ficha de una película
- [x] Parecidas que te van a gustar
- [x] Qué opina la gente
- [x] Preguntas en lenguaje normal
- [x] Una demo pública, sin instalar nada

## Después de la versión 1

- Cuentas de usuario
- App de móvil
- Más idiomas
