# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_card.py 1867
           title: El faro del desierto
            year: 1979
           genre: Ciencia ficción
          rating: 8.1
predicted_rating: 7.1
       leo_likes: 0.95
    poster_genre: Ciencia ficción
         reviews: {'count': 7, 'positive': 1.0}
        parecida: El códice de Nora · Ciencia ficción · 8.0
        parecida: El sueño de Teo · Ciencia ficción · 9.5
        parecida: El río del eco · Ciencia ficción · 8.4
        parecida: El silencio del invierno · Ciencia ficción · 7.9
        parecida: Julia y el océano · Ciencia ficción · 7.7
```

**terminal** · `coste`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_speed_old.py
1: 1.25 s
2: 0.05 s
3: 0.03 s
```

**terminal** · `rutas`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest -q tests --ignore=tests/test_assistant.py --ignore=tests/test_v1.py
...................
19 passed in 14.05s
```

**terminal** · `try_card_1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_card.py 1867
           title: El faro del desierto
            year: 1979
           genre: Ciencia ficción
          rating: 8.1
```

**terminal** · `try_card_2`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_card.py 1867
           title: El faro del desierto
            year: 1979
           genre: Ciencia ficción
          rating: 8.1
predicted_rating: 7.1
       leo_likes: 0.95
    poster_genre: Ciencia ficción
         reviews: {'count': 7, 'positive': 1.0}
        parecida: El océano de Vera · Acción · 7.0
        parecida: El primer planeta · Acción · 6.8
        parecida: La isla del verano · Acción · 7.4
        parecida: El faro frío · Acción · 7.4
        parecida: El río en la Luna · Acción · 7.4
```

**terminal** · `ficha_drama`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_card.py 8
           title: El puente de Hugo
            year: 2018
           genre: Drama
          rating: 7.2
predicted_rating: 7.0
       leo_likes: 0.2
    poster_genre: None
         reviews: {'count': 0, 'positive': None}
        parecida: Dario y el invierno · Terror · 5.8
        parecida: El tren y el río · Terror · 5.5
        parecida: El planeta del códice · Terror · 5.3
        parecida: La señal del bosque · Terror · 5.3
        parecida: La promesa en la Luna · Terror · 5.7
```

**terminal** · `velocidad`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_speed.py
get_services: 1.31 s
movie_card(1867): 258 ms
movie_card(1): 71 ms
movie_card(2): 29 ms
```

**terminal** · `test_1_verde`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -v
tests/test_v1.py::test_movie_card_is_complete PASSED
tests/test_v1.py::test_similar_respect_min_rating SKIPPED (historia 2: parecidas)
tests/test_v1.py::test_reviews_give_positive_share SKIPPED (historia 3: opinión)
tests/test_v1.py::test_chat_uses_catalog_titles SKIPPED (historia 4: chat)
tests/test_v1.py::test_public_site_is_fast SKIPPED (historia 5: web pública)
============================= 1 passed, 4 skipped in 22.76s =============================
```

**terminal** · `test_2`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -v
tests/test_v1.py::test_movie_card_is_complete PASSED
tests/test_v1.py::test_similar_respect_min_rating PASSED
tests/test_v1.py::test_reviews_give_positive_share SKIPPED (historia 3: opinión)
tests/test_v1.py::test_chat_uses_catalog_titles SKIPPED (historia 4: chat)
tests/test_v1.py::test_public_site_is_fast SKIPPED (historia 5: web pública)
============================= 2 passed, 3 skipped in 24.25s =============================
```

**terminal** · `ejercicio_2`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -v
tests/test_v1.py::test_movie_card_is_complete PASSED
tests/test_v1.py::test_similar_respect_min_rating PASSED
tests/test_v1.py::test_reviews_give_positive_share PASSED
tests/test_v1.py::test_chat_uses_catalog_titles SKIPPED (historia 4: chat)
tests/test_v1.py::test_public_site_is_fast SKIPPED (historia 5: web pública)
============================= 3 passed, 2 skipped in 23.96s =============================
```

**terminal** · `test_rojo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -v
tests/test_v1.py::test_movie_card_is_complete PASSED
tests/test_v1.py::test_similar_respect_min_rating FAILED
tests/test_v1.py::test_reviews_give_positive_share PASSED
tests/test_v1.py::test_chat_uses_catalog_titles SKIPPED (historia 4: chat)
tests/test_v1.py::test_public_site_is_fast SKIPPED (historia 5: web pública)
E       AssertionError: ['Acción', 'Acción', 'Acción', 'Acción', 'Acción']
E       assert 0 >= 3
FAILED tests/test_v1.py::test_similar_respect_min_rating - AssertionError: ['Acción', '...
======================== 1 failed, 2 passed, 2 skipped in 24.41s ========================
```

**terminal** · `breakpoint_1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -k similar
>>>>>>>>>>>>>>>>>>>>>>>> PDB set_trace (IO-capturing turned off) >>>>>>>>>>>>>>>>>>>>>>>>
> c:\users\leo\curso-python-ia\cinebot\src\cinebot\services.py(28)similar()
-> sims = cosine(self.vectors, self.vectors[movie_id])
```

**terminal** · `breakpoint_2`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -k similar
>>>>>>>>>>>>>>>>>>>>>>>> PDB set_trace (IO-capturing turned off) >>>>>>>>>>>>>>>>>>>>>>>>
> c:\users\leo\curso-python-ia\cinebot\src\cinebot\services.py(28)similar()
-> sims = cosine(self.vectors, self.vectors[movie_id])
(Pdb) p movie_id
1867
(Pdb) p self.catalog.loc[movie_id, "title"]
'El faro del desierto'
(Pdb) n
> c:\users\leo\curso-python-ia\cinebot\src\cinebot\services.py(29)similar()
-> order = sims.argsort()[::-1]
(Pdb) p sims.argmax()
np.int64(1867)
```

**terminal** · `breakpoint_3`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -k similar
>>>>>>>>>>>>>>>>>>>>>>>> PDB set_trace (IO-capturing turned off) >>>>>>>>>>>>>>>>>>>>>>>>
> c:\users\leo\curso-python-ia\cinebot\src\cinebot\services.py(28)similar()
-> sims = cosine(self.vectors, self.vectors[movie_id])
(Pdb) p movie_id
1867
(Pdb) p self.catalog.loc[movie_id, "title"]
'El faro del desierto'
(Pdb) n
> c:\users\leo\curso-python-ia\cinebot\src\cinebot\services.py(29)similar()
-> order = sims.argsort()[::-1]
(Pdb) p sims.argmax()
np.int64(1867)
(Pdb) p self.catalog.iloc[movie_id][["movie_id", "title", "genre"]]
movie_id                      1868
title       La colina de la huella
genre                       Acción
Name: 1868, dtype: object
(Pdb) p self.catalog.index[:3]
RangeIndex(start=1, stop=4, step=1, name='movie_id')
(Pdb) q
```

**terminal** · `arreglo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -v
tests/test_v1.py::test_movie_card_is_complete PASSED
tests/test_v1.py::test_similar_respect_min_rating PASSED
tests/test_v1.py::test_reviews_give_positive_share PASSED
tests/test_v1.py::test_chat_uses_catalog_titles SKIPPED (historia 4: chat)
tests/test_v1.py::test_public_site_is_fast SKIPPED (historia 5: web pública)
============================= 3 passed, 2 skipped in 24.92s =============================
```

**terminal** · `ficha_buena`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_card.py 1867
           title: El faro del desierto
            year: 1979
           genre: Ciencia ficción
          rating: 8.1
predicted_rating: 7.1
       leo_likes: 0.95
    poster_genre: Ciencia ficción
         reviews: {'count': 7, 'positive': 1.0}
        parecida: El códice de Nora · Ciencia ficción · 8.0
        parecida: El sueño de Teo · Ciencia ficción · 9.5
        parecida: El río del eco · Ciencia ficción · 8.4
        parecida: El silencio del invierno · Ciencia ficción · 7.9
        parecida: Julia y el océano · Ciencia ficción · 7.7
```
