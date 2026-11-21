# In the terminal

The commands and real outputs shown in the video, in order.

**Windows PowerShell** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python bench.py
First call:   76.8 ms
After that:   22.8 ms
```

**Windows PowerShell** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python bench.py
First call:   85.6 ms
After that:    2.3 ms
```

**Windows PowerShell** · `polars`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add numba polars
Resolved 144 packages in 204ms
Installed 5 packages in 404ms
 + numba==0.68.1
 + polars==2.1.0
```

**Windows PowerShell** · `polars`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python tables.py
6,000 rows: pandas 0.0022 s · Polars 0.0076 s
20 million: pandas 0.5084 s · Polars 0.0793 s
```

**Windows PowerShell** · `perfil_import`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python -m cProfile -s cumtime slow.py
         5246964 function calls (5081134 primitive calls) in 7.694 seconds
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    7.714    7.714 slow.py:1(<module>)
        1    0.000    0.000    6.790    6.790 tools.py:1(<module>)
        1    0.000    0.000    3.235    3.235 ml.py:1(<module>)
```

**Windows PowerShell** · `perfil_funciones`

```text
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
       20    0.001    0.000    0.919    0.046 tools.py:35(similar_to)
       20    0.008    0.000    0.883    0.044 ml.py:94(recommend)
       20    0.001    0.000    0.336    0.017 ml.py:62(similar_movies)
       20    0.001    0.000    0.232    0.012 ml.py:85(movie_sentiment)
       40    0.001    0.000    0.216    0.005 readers.py:1304(read_csv)
       20    0.001    0.000    0.167    0.008 ml.py:49(movie_vectors)
       20    0.000    0.000    0.167    0.008 pipeline.py:882(predict_proba)
       20    0.000    0.000    0.130    0.006 data.py:9(load_catalog)
       20    0.001    0.000    0.081    0.004 numpy_pickle.py:680(load)
       20    0.001    0.000    0.004    0.000 ml.py:57(cosine)
```

**Windows PowerShell** · `cronometro_antes`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python bench.py
First call:   76.8 ms
After that:   22.8 ms
The Lighthouse of the Desert (1979) · rating 8.1
The River of the Echo (1968) · rating 8.4
Dario and the Promise (1989) · rating 7.8
```

**Windows PowerShell** · `antes_despues`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python bench.py
First call:   85.6 ms
After that:    2.3 ms
The Lighthouse of the Desert (1979) · rating 8.1
The River of the Echo (1968) · rating 8.4
Dario and the Promise (1989) · rating 7.8
```

**Windows PowerShell** · `antes_despues`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_ml.py
collected 4 items
tests\test_ml.py ....                                [100%]
==================== 4 passed in 3.13s ====================
```

**Windows PowerShell** · `ficha_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python card.py
Call 1: 27.150 ms
Call 2: 0.001 ms
CacheInfo(hits=1, misses=1, maxsize=256, currsize=1)
```

**Windows PowerShell** · `numba_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python smooth.py
Python       0.159 s  5.0607
Numba, 1st   0.808 s  5.0607
Numba, 2nd   0.002 s  5.0607
```
