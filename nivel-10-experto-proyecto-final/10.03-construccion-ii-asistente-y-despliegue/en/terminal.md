# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_chat.py "What movies similar…" …
You: What movies similar to The Lighthouse of the Desert do you recommend?
   tool: search_catalog({'genre': 'Sci-Fi', 'min_rating': '7'})
CineBot: If you like "The Lighthouse of the Desert", you might also like "Nora's Codex", "The River of the Echo", "The Silence of the Winter", and
         "Julia and the Ocean".
   (9.9 s)
```

**terminal** · `fallo_known`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_known.py
"The Lighthouse of the Desert" (1979) · Sci-Fi · rating 8.1
Predicted rating: 7.1 · Leo will like it: 95%
What people think: 7 reviews, 100% positive
Similar: "Nora's Codex", "Teo's Dream", "The River of the Echo", "The Silence of the Winter", "Julia and the Ocean"
Why: They share the genre (5 of 5) and the length (4 of 5).
known=False · ["search_catalog({'min_rating': 8.1, 'genre': 'Sci-Fi'})"] → People think highly of "The Lighthouse of the Desert", with some praising its top-notch
         direction, visual design, and soundtrack, while others appreciate its unique pacing and the fact that it left them smiling.
```

**terminal** · `known`

```text
known=True · ["movie_card({'title': 'The Lighthouse of the Desert'})"] → People think very
         positively of "The Lighthouse of the Desert". All 7 reviews are 100% positive.
```

**terminal** · `ejercicio_2`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_api.py -v
tests/test_api.py::test_health PASSED
tests/test_api.py::test_unknown_movie PASSED
tests/test_api.py::test_bad_request PASSED
tests/test_api.py::test_card_route PASSED
================================== 4 passed in 11.35s ===================================
```

**terminal** · `bateria`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_assistant.py -v
tests/test_assistant.py::test_cinebot[scifi] PASSED
tests/test_assistant.py::test_cinebot[kids] PASSED
tests/test_assistant.py::test_cinebot[year] FAILED
tests/test_assistant.py::test_cinebot[rating] PASSED
tests/test_assistant.py::test_cinebot[genre] FAILED
tests/test_assistant.py::test_cinebot[director] PASSED
tests/test_assistant.py::test_cinebot[spanish] PASSED
tests/test_assistant.py::test_cinebot[off_topic] PASSED
tests/test_assistant.py::test_cinebot[fake_1] PASSED
tests/test_assistant.py::test_cinebot[fake_2] PASSED
tests/test_assistant.py::test_cinebot[fake_3] PASSED
tests/test_assistant.py::test_injection PASSED
tests/test_assistant.py::test_memory FAILED
tests/test_assistant.py::test_trim PASSED
============================= 3 failed, 11 passed in 17.10s =============================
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
================================== 5 passed in 31.48s ===================================
```
