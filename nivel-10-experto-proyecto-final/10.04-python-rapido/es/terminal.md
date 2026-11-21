# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**Windows PowerShell** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python bench.py
Primera llamada:   97.9 ms
Las siguientes:    30.6 ms
```

**Windows PowerShell** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python bench.py
Primera llamada:  105.8 ms
Las siguientes:     2.9 ms
```

**Windows PowerShell** · `polars`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add numba polars
Resolved 144 packages in 900ms
Installed 5 packages in 399ms
 + numba==0.68.1
 + polars==2.1.0
```

**Windows PowerShell** · `polars`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python tables.py
6.000 filas: pandas 0.0011 s · Polars 0.0430 s
20 millones: pandas 0.2804 s · Polars 0.0732 s
```

**Windows PowerShell** · `perfil_import`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python -m cProfile -s cumtime slow.py
         5247239 function calls (5081423 primitive calls) in 8.152 seconds
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    8.174    8.174 slow.py:1(<module>)
        1    0.000    0.000    7.119    7.119 tools.py:1(<module>)
        1    0.000    0.000    3.540    3.540 ml.py:1(<module>)
```

**Windows PowerShell** · `perfil_funciones`

```text
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
       20    0.001    0.000    1.051    0.053 tools.py:35(similar_to)
       20    0.010    0.001    1.007    0.050 ml.py:94(recommend)
       20    0.001    0.000    0.389    0.019 ml.py:62(similar_movies)
       20    0.001    0.000    0.292    0.015 ml.py:85(movie_sentiment)
       40    0.001    0.000    0.273    0.007 readers.py:1304(read_csv)
       20    0.001    0.000    0.192    0.010 ml.py:49(movie_vectors)
       20    0.000    0.000    0.167    0.008 pipeline.py:882(predict_proba)
       20    0.001    0.000    0.151    0.008 data.py:9(load_catalog)
       20    0.001    0.000    0.085    0.004 numpy_pickle.py:680(load)
       20    0.001    0.000    0.006    0.000 ml.py:57(cosine)
```

**Windows PowerShell** · `cronometro_antes`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python bench.py
Primera llamada:   97.9 ms
Las siguientes:    30.6 ms
El faro del desierto (1979) · nota 8.1
El río del eco (1968) · nota 8.4
Dario y la promesa (1989) · nota 7.8
```

**Windows PowerShell** · `antes_despues`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python bench.py
Primera llamada:  105.8 ms
Las siguientes:     2.9 ms
El faro del desierto (1979) · nota 8.1
El río del eco (1968) · nota 8.4
Dario y la promesa (1989) · nota 7.8
```

**Windows PowerShell** · `antes_despues`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_ml.py
collected 4 items
tests\test_ml.py ....                                [100%]
==================== 4 passed in 3.84s ====================
```

**Windows PowerShell** · `ficha_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python card.py
Llamada 1: 38.074 ms
Llamada 2: 0.001 ms
CacheInfo(hits=1, misses=1, maxsize=256, currsize=1)
```

**Windows PowerShell** · `numba_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python smooth.py
Python       0.292 s  5.0607
Numba, 1.ª   1.376 s  5.0607
Numba, 2.ª   0.004 s  5.0607
```
