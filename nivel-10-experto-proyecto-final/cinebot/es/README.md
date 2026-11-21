# CineBot

Un asistente de cine que recomienda películas, lee reseñas
y responde con sus fuentes. Proyecto final del curso Python para IA.

![CineBot respondiendo en la web](docs/demo.png)

## Qué hace

- Predice la nota de una película y recomienda otras parecidas.
- Adivina el género de una película por su cartel.
- Lee las reseñas y dice si la película gustó.
- Responde preguntas con RAG y herramientas, y cita sus fichas.

## Arquitectura

    datos → modelos → asistente → API → web

## Cómo probarlo

    uv sync --extra ai
    uv run python scripts/index.py
    uv run cinebot chat
    docker compose up

## Qué aprendí

- Medir antes de optimizar: lo lento era el modelo.
- Las métricas honestas valen más que un 99 %.

## Limitaciones

- El catálogo es sintético: 5.000 películas inventadas.
- Con la ironía, el sentimiento todavía se equivoca.
