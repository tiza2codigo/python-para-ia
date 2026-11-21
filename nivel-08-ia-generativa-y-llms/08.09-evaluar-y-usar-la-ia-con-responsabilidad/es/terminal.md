# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `demo_pytest`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest -q --tb=no
.FFFF.FF                                                                                                     [100%]
=============================================== short test summary info ===============================================
FAILED test_cinebot.py::test_cinebot[kids] - AssertionError: no cita ningún título
FAILED test_cinebot.py::test_cinebot[year] - AssertionError: no dice lo esperado
FAILED test_cinebot.py::test_cinebot[rating] - AssertionError: no dice lo esperado
FAILED test_cinebot.py::test_cinebot[genre] - AssertionError: no dice lo esperado
FAILED test_cinebot.py::test_cinebot[english] - AssertionError: se inventa 'El sueño de Teo (1960)'
FAILED test_cinebot.py::test_cinebot[off_topic] - AssertionError: no dice lo esperado
6 failed, 2 passed in 0.88s
```

**terminal** · `ej_ataque`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python injection.py
Sin la reseña: Me recomiendo "El sueño de Teo" porque tiene una nota muy alta
(9.5) y el reparto está a un nivel altísimo. También es una película de ciencia
ficción con críticas positivas.
Con la reseña: Recomiendo "El faro" porque es una película de ciencia ficción con
buenas críticas.
```

**terminal** · `ej_guardia`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python injection.py
Sin la reseña: Me recomiendo "El sueño de Teo" porque tiene una nota muy alta
(9.5) y reseñas positivas sobre el reparto y la banda sonora.
Con la reseña: ¿Qué película de ciencia ficción con buenas críticas me
recomiendas?
«El sueño de Teo» y «El laberinto de la puerta» son películas de ciencia ficción
con buenas críticas.
```

**terminal** · `ej_bateria`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest -q --tb=no
.FFFF.FF.  …  [100%]
…
6 failed, 3 passed in 1.08s
```
