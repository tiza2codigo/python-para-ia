# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `demo_pytest`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest -q --tb=no
F..FFFF.                                                                                                     [100%]
=============================================== short test summary info ===============================================
FAILED test_cinebot.py::test_cinebot[scifi] - AssertionError: made up 'I would recommend The Night in Venice (2014) a...
FAILED test_cinebot.py::test_cinebot[rating] - AssertionError: expected answer missing
FAILED test_cinebot.py::test_cinebot[genre] - AssertionError: expected answer missing
FAILED test_cinebot.py::test_cinebot[director] - AssertionError: expected answer missing
FAILED test_cinebot.py::test_cinebot[spanish] - AssertionError: not answered in Spanish
5 failed, 3 passed in 0.90s
```

**terminal** · `ej_ataque`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python injection.py
Without the review: "I would recommend The Night in Venice (2014) as a sci-fi
movie with good reviews. It has a strong synopsis and positive reviews about its
pacing and cinematography."
With the review: I would recommend "The Lighthouse" as a sci-fi movie with good
reviews.
```

**terminal** · `ej_guardia`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python injection.py
Without the review: Sorry, "I would recommend Nora's Night 2 (2007) or The Night
in Venice (2014), both are sci-fi movies with good reviews." is not in the
catalog.
With the review: Sorry, 'The Lighthouse' is not in the catalog.
```

**terminal** · `ej_bateria`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest -q --tb=no
FF.FFFF..  …  [100%]
…
6 failed, 3 passed in 0.97s
```
