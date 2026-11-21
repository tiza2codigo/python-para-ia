# In the terminal

The commands and real outputs shown in the video, in order.

**Windows PowerShell** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
My collection: 3 movies
1 Add · 2 List · 3 Rate · 4 Best · 5 Search · 6 Recommend · 7 Quit
Option: 6
Catalog movie: The Storm and the Road
The Letter in the Desert (2020) · Sci-Fi · 99%
Marco's River (2022) · Sci-Fi · 98%
The Bridge of the Forest (2021) · Sci-Fi · 98%
Iris's Trace (2013) · Sci-Fi · 97%
The Coast in the Desert (2017) · Sci-Fi · 99%
```

**Windows PowerShell** · `compare_run`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python compare.py
linear: R² 0.285 ± 0.017
forest: R² 0.185 ± 0.023
PS C:\Users\leo\curso-python-ia\cinebot> uv run python compare.py
linear: R² 0.425 ± 0.016
forest: R² 0.300 ± 0.020
```

**Windows PowerShell** · `train1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python train.py
Rating: R² 0.425
Emma Martínez: 7.7
Lukas Becker: 5.9
```

**Windows PowerShell** · `similar_run`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python similar.py
                             title     genre  year  similarity
3946                 The Lost Tide  Thriller  2019       0.993
4527          The Forbidden Bridge  Thriller  2016       0.984
259              The Eternal Train  Thriller  2024       0.982
3546            Greta's Lighthouse  Thriller  2020       0.979
3378  The Lighthouse and the Train  Thriller  2024       0.976
```

**Windows PowerShell** · `leo_run`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python train.py
Rating: R² 0.425
Leo: accuracy 0.788
Emma Martínez: 7.7
Lukas Becker: 5.9
PS C:\Users\leo\curso-python-ia\cinebot> uv run python similar.py
                             title     genre  year  similarity
3946                 The Lost Tide  Thriller  2019       0.993
4527          The Forbidden Bridge  Thriller  2016       0.984
259              The Eternal Train  Thriller  2024       0.982
3546            Greta's Lighthouse  Thriller  2020       0.979
3378  The Lighthouse and the Train  Thriller  2024       0.976
                             title     genre  year  like
4527          The Forbidden Bridge  Thriller  2016  0.53
259              The Eternal Train  Thriller  2024  0.55
3378  The Lighthouse and the Train  Thriller  2024  0.63
4348         The Mirror of the Ice  Thriller  2021  0.56
4532   The Key and the Inheritance  Thriller  2019  0.63
```

**Windows PowerShell** · `sesion_leo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
My collection: 3 movies
1 Add · 2 List · 3 Rate · 4 Best · 5 Search · 6 Recommend · 7 Quit
Option: 6
Catalog movie: The Storm and the Road
The Letter in the Desert (2020) · Sci-Fi · 99%
Marco's River (2022) · Sci-Fi · 98%
The Bridge of the Forest (2021) · Sci-Fi · 98%
Iris's Trace (2013) · Sci-Fi · 97%
The Coast in the Desert (2017) · Sci-Fi · 99%
1 Add · 2 List · 3 Rate · 4 Best · 5 Search · 6 Recommend · 7 Quit
Option: 6
Catalog movie: The Matrix
That movie isn't in the catalog.
1 Add · 2 List · 3 Rate · 4 Best · 5 Search · 6 Recommend · 7 Quit
Option: 7
See you soon!
```

**Windows PowerShell** · `pytest`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
collected 15 items

tests\test_collection.py .....                       [ 33%]
tests\test_ml.py ...                                 [ 53%]
tests\test_movie.py ....                             [ 80%]
tests\test_storage.py ...                            [100%]

=================== 15 passed in 5.11s ====================
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff check
All checks passed!
```

**Windows PowerShell** · `vistas`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python seen.py
                     title  liked
113           Iris's Trace      1
868  The Mirror of the Ice      0
```

**Windows PowerShell** · `sesion_ana`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
My collection: 3 movies
1 Add · 2 List · 3 Rate · 4 Best · 5 Search · 6 Recommend · 7 Quit
Option: 6
Catalog movie: The River of the Moon
You won't like any of the similar ones.
1 Add · 2 List · 3 Rate · 4 Best · 5 Search · 6 Recommend · 7 Quit
Option: 7
See you soon!
```

**Windows PowerShell** · `solucion`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
collected 16 items

tests\test_collection.py .....                       [ 31%]
tests\test_ml.py ....                                [ 56%]
tests\test_movie.py ....                             [ 81%]
tests\test_storage.py ...                            [100%]

=================== 16 passed in 5.31s ====================
```
