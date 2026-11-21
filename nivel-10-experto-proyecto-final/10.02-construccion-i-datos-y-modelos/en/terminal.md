# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_card.py 1867
           title: The Lighthouse of the Desert
            year: 1979
           genre: Sci-Fi
          rating: 8.1
predicted_rating: 7.1
       leo_likes: 0.95
    poster_genre: Sci-Fi
         reviews: {'count': 7, 'positive': 1.0}
         similar: Nora's Codex · Sci-Fi · 8.0
         similar: Teo's Dream · Sci-Fi · 9.5
         similar: The River of the Echo · Sci-Fi · 8.4
         similar: The Silence of the Winter · Sci-Fi · 7.9
         similar: Julia and the Ocean · Sci-Fi · 7.7
```

**terminal** · `coste`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_speed_old.py
1: 1.48 s
2: 0.04 s
3: 0.04 s
```

**terminal** · `rutas`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest -q tests --ignore=tests/test_assistant.py --ignore=tests/test_v1.py
...................
19 passed in 14.21s
```

**terminal** · `try_card_1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_card.py 1867
           title: The Lighthouse of the Desert
            year: 1979
           genre: Sci-Fi
          rating: 8.1
```

**terminal** · `try_card_2`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_card.py 1867
           title: The Lighthouse of the Desert
            year: 1979
           genre: Sci-Fi
          rating: 8.1
predicted_rating: 7.1
       leo_likes: 0.95
    poster_genre: Sci-Fi
         reviews: {'count': 7, 'positive': 1.0}
         similar: Vera's Ocean · Action · 7.0
         similar: The First Planet · Action · 6.8
         similar: The Island of the Summer · Action · 7.4
         similar: The Cold Lighthouse · Action · 7.4
         similar: The River in the Moon · Action · 7.4
```

**terminal** · `ficha_drama`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_card.py 8
           title: Hugo's Bridge
            year: 2018
           genre: Drama
          rating: 7.2
predicted_rating: 7.0
       leo_likes: 0.2
    poster_genre: None
         reviews: {'count': 0, 'positive': None}
         similar: Dario and the Winter · Horror · 5.8
         similar: The Train and the River · Horror · 5.5
         similar: The Planet of the Codex · Horror · 5.3
         similar: The Signal of the Forest · Horror · 5.3
         similar: The Promise in the Moon · Horror · 5.7
```

**terminal** · `velocidad`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_speed.py
get_services: 1.22 s
movie_card(1867): 265 ms
movie_card(1): 68 ms
movie_card(2): 34 ms
```

**terminal** · `test_1_verde`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -v
tests/test_v1.py::test_movie_card_is_complete PASSED
tests/test_v1.py::test_similar_respect_min_rating SKIPPED (story 2: similar)
tests/test_v1.py::test_reviews_give_positive_share SKIPPED (story 3: reviews)
tests/test_v1.py::test_chat_uses_catalog_titles SKIPPED (story 4: chat)
tests/test_v1.py::test_public_site_is_fast SKIPPED (story 5: public site)
============================= 1 passed, 4 skipped in 23.97s =============================
```

**terminal** · `test_2`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -v
tests/test_v1.py::test_movie_card_is_complete PASSED
tests/test_v1.py::test_similar_respect_min_rating PASSED
tests/test_v1.py::test_reviews_give_positive_share SKIPPED (story 3: reviews)
tests/test_v1.py::test_chat_uses_catalog_titles SKIPPED (story 4: chat)
tests/test_v1.py::test_public_site_is_fast SKIPPED (story 5: public site)
============================= 2 passed, 3 skipped in 14.13s =============================
```

**terminal** · `ejercicio_2`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -v
tests/test_v1.py::test_movie_card_is_complete PASSED
tests/test_v1.py::test_similar_respect_min_rating PASSED
tests/test_v1.py::test_reviews_give_positive_share PASSED
tests/test_v1.py::test_chat_uses_catalog_titles SKIPPED (story 4: chat)
tests/test_v1.py::test_public_site_is_fast SKIPPED (story 5: public site)
============================= 3 passed, 2 skipped in 14.04s =============================
```

**terminal** · `test_rojo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_v1.py -v
tests/test_v1.py::test_movie_card_is_complete PASSED
tests/test_v1.py::test_similar_respect_min_rating FAILED
tests/test_v1.py::test_reviews_give_positive_share PASSED
tests/test_v1.py::test_chat_uses_catalog_titles SKIPPED (story 4: chat)
tests/test_v1.py::test_public_site_is_fast SKIPPED (story 5: public site)
E       AssertionError: ['Action', 'Action', 'Action', 'Action', 'Action']
E       assert 0 >= 3
FAILED tests/test_v1.py::test_similar_respect_min_rating - AssertionError: ['Action', '...
======================== 1 failed, 2 passed, 2 skipped in 17.55s ========================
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
'The Lighthouse of the Desert'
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
'The Lighthouse of the Desert'
(Pdb) n
> c:\users\leo\curso-python-ia\cinebot\src\cinebot\services.py(29)similar()
-> order = sims.argsort()[::-1]
(Pdb) p sims.argmax()
np.int64(1867)
(Pdb) p self.catalog.iloc[movie_id][["movie_id", "title", "genre"]]
movie_id                     1868
title       The Hill of the Trace
genre                      Action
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
tests/test_v1.py::test_chat_uses_catalog_titles SKIPPED (story 4: chat)
tests/test_v1.py::test_public_site_is_fast SKIPPED (story 5: public site)
============================= 3 passed, 2 skipped in 24.55s =============================
```

**terminal** · `ficha_buena`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/try_card.py 1867
           title: The Lighthouse of the Desert
            year: 1979
           genre: Sci-Fi
          rating: 8.1
predicted_rating: 7.1
       leo_likes: 0.95
    poster_genre: Sci-Fi
         reviews: {'count': 7, 'positive': 1.0}
         similar: Nora's Codex · Sci-Fi · 8.0
         similar: Teo's Dream · Sci-Fi · 9.5
         similar: The River of the Echo · Sci-Fi · 8.4
         similar: The Silence of the Winter · Sci-Fi · 7.9
         similar: Julia and the Ocean · Sci-Fi · 7.7
```
