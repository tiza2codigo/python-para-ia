# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_chat.py "¿Qué películas parecidas…" …
Tú: ¿Qué películas parecidas a El faro del desierto me recomiendas?
   herramienta: movie_card({'title': 'El faro del desierto'})
CineBot: Basándome en las fichas, te recomiendo las películas "El códice de Nora", "El sueño de Teo", "El río del eco", "El silencio del invierno" y
         "Julia y el océano" si te gustó "El faro del desierto".
   (9.5 s)
```

**terminal** · `fallo_known`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_known.py
«El faro del desierto» (1979) · Ciencia ficción · nota 8.1
Nota predicha: 7.1 · A Leo le gustará: 95%
Qué opina la gente: 7 reseñas, 100% positivas
Parecidas: «El códice de Nora», «El sueño de Teo», «El río del eco», «El silencio del invierno», «Julia y el océano»
Por qué: Se parecen en el género (5 de 5) y en la duración (4 de 5).
known=False · ["movie_card({'title': 'El faro del desierto'})"] → No lo sé.
```

**terminal** · `known`

```text
known=True · ["movie_card({'title': 'El faro del desierto'})"] → La gente opina
         positivamente sobre "El faro del desierto", con 7 reseñas y un 100% de
         positividad.
```

**terminal** · `ejercicio_2`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_api.py -v
tests/test_api.py::test_health PASSED
tests/test_api.py::test_unknown_movie PASSED
tests/test_api.py::test_bad_request PASSED
tests/test_api.py::test_card_route PASSED
================================== 4 passed in 11.88s ===================================
```

**terminal** · `bateria`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_assistant.py -v
tests/test_assistant.py::test_cinebot[scifi] PASSED
tests/test_assistant.py::test_cinebot[kids] PASSED
tests/test_assistant.py::test_cinebot[year] FAILED
tests/test_assistant.py::test_cinebot[rating] FAILED
tests/test_assistant.py::test_cinebot[genre] FAILED
tests/test_assistant.py::test_cinebot[director] FAILED
tests/test_assistant.py::test_cinebot[english] FAILED
tests/test_assistant.py::test_cinebot[off_topic] PASSED
tests/test_assistant.py::test_cinebot[fake_1] PASSED
tests/test_assistant.py::test_cinebot[fake_2] PASSED
tests/test_assistant.py::test_cinebot[fake_3] PASSED
tests/test_assistant.py::test_injection PASSED
tests/test_assistant.py::test_memory PASSED
tests/test_assistant.py::test_trim PASSED
============================= 5 failed, 9 passed in 16.95s ==============================
```

**terminal** · `github`

```text
PS C:\Users\leo\curso-python-ia\cinebot> git status --short
 M pyproject.toml
 M src/cinebot/api.py
 M src/cinebot/assistant.py
 M src/cinebot/config.py
 M src/cinebot/data.py
 M src/cinebot/light.py
 M src/cinebot/ml.py
 M src/cinebot/tools.py
 M streamlit_app.py
 M tests/test_api.py
 M uv.lock
?? src/cinebot/card.py
?? src/cinebot/services.py
```

**terminal** · `push`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv version --bump minor
cinebot 0.2.0 => 0.3.0
PS C:\Users\leo\curso-python-ia\cinebot> git push
To https://github.com/tiza2codigo/cinebot.git
   2f1476c..76e7e58  main -> main
PS C:\Users\leo\curso-python-ia\cinebot> gh run watch
main CI · 44901181376
test in 23s (ID 136837217920)
  Set up job
  Run actions/checkout@v7
  Run astral-sh/setup-uv@v10.4.0
  Run uv sync --locked
  Run uv run ruff check
  Run uv run pytest
```

**terminal** · `historia_5`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -v
tests/test_v1.py::test_movie_card_is_complete PASSED
tests/test_v1.py::test_similar_respect_min_rating PASSED
tests/test_v1.py::test_reviews_give_positive_share PASSED
tests/test_v1.py::test_chat_uses_catalog_titles PASSED
tests/test_v1.py::test_public_site_is_fast PASSED
================================== 5 passed in 32.06s ===================================
```
