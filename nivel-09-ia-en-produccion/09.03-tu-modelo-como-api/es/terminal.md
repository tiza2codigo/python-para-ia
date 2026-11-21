# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**Windows PowerShell** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
200 [{'movie_id': 3798, 'title': 'El tren en Berlín', 'year': 2010, 'genre': 'Thriller',
 'rating': 7.0, 'like': 0.56}, {'movie_id': 4528, 'title': 'El puente prohibido', 'year'
: 2016, 'genre': 'Thriller', 'rating': 7.0, 'like': 0.53}, {'movie_id': 260, 'title': 'E
l tren eterno', 'year': 2024, 'genre': 'Thriller', 'rating': 7.0, 'like': 0.55}]
```

**Windows PowerShell** · `demo_v1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add fastapi uvicorn httpx
Resolved 133 packages in 217ms
Installed 3 packages in 41ms
 + fastapi==0.165.0
 + starlette==1.10.0
```

**uvicorn** · `demo_uvicorn`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run uvicorn cinebot.api:app --reload
INFO:     Will watch for changes in these directories: ['C:\\Users\\leo\\curso-python-ia
\\cinebot']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [17168] using WatchFiles
INFO:     Started server process [22952]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     127.0.0.1:65158 - "GET /health HTTP/1.1" 200 OK
```

**Windows PowerShell** · `demo_uvicorn`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
200 {'status': 'ok'}
```

**Windows PowerShell** · `demo_movies_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
200 {'movie_id': 42, 'title': 'El puente secreto', 'year': 2024, 'genre': 'Comedia', 'ra
ting': 5.8}
404 {'detail': 'Película no encontrada'}
422 {'detail': [{'type': 'int_parsing', 'loc': ['path', 'movie_id'], 'msg': 'Input shoul
d be a valid integer, unable to parse string as an integer', 'input': 'abc'}]}
```

**Windows PowerShell** · `demo_recommend_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
200 [{'movie_id': 3798, 'title': 'El tren en Berlín', 'year': 2010, 'genre': 'Thriller',
 'rating': 7.0, 'like': 0.56}, {'movie_id': 4528, 'title': 'El puente prohibido', 'year'
: 2016, 'genre': 'Thriller', 'rating': 7.0, 'like': 0.53}, {'movie_id': 260, 'title': 'E
l tren eterno', 'year': 2024, 'genre': 'Thriller', 'rating': 7.0, 'like': 0.55}]
422 {'detail': [{'type': 'less_than_equal', 'loc': ['body', 'k'], 'msg': 'Input should b
e less than or equal to 10', 'input': 50, 'ctx': {'le': 10}}]}
['Alma y el bosque', 'Alma y el camino', 'Alma y el códice']
```

**Windows PowerShell** · `demo_ask`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
200 {'answer': 'Sí, te recomiendo "El tren y la niebla" (2007) con una nota de 8.8. Tamb
ién te sugiero "La promesa y la memoria" (1999) y "La máscara y el verano" (2012), ambas
 con una nota de 8.6.', 'sources': ['El invierno y la estrella', 'Oscar y la frontera', 
'El silencio en Tokio', 'El códice de la noche']}
22.6 s
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
200 {'answer': 'Sí, te recomiendo "El tren y la niebla" (2007) con una nota de 8.8. Tamb
ién te sugiero "La promesa y la memoria" (1999) y "La máscara y el verano" (2012), ambas
 con una nota de 8.6.', 'sources': ['El invierno y la estrella', 'Oscar y la frontera', 
'El silencio en Tokio', 'El códice de la noche']}
0.6 s
```

**Windows PowerShell** · `conversacion_medida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python bench.py
50 peticiones en 1.93 s: 39 ms cada una
```

**Windows PowerShell** · `conversacion_lifespan`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python bench.py
50 peticiones en 0.53 s: 11 ms cada una
```

**Windows PowerShell** · `ejercicio_pytest`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_api.py -v
tests/test_api.py::test_health PASSED                    [ 33%]
tests/test_api.py::test_unknown_movie PASSED             [ 66%]
tests/test_api.py::test_bad_request PASSED               [100%]
====================== 3 passed in 8.94s ======================
```
