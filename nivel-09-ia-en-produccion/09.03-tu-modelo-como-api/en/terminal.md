# In the terminal

The commands and real outputs shown in the video, in order.

**Windows PowerShell** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
200 [{'movie_id': 3798, 'title': 'The Train in Berlin', 'year': 2010, 'genre': 'Thriller
', 'rating': 7.0, 'like': 0.56}, {'movie_id': 4528, 'title': 'The Forbidden Bridge', 'ye
ar': 2016, 'genre': 'Thriller', 'rating': 7.0, 'like': 0.53}, {'movie_id': 260, 'title':
 'The Eternal Train', 'year': 2024, 'genre': 'Thriller', 'rating': 7.0, 'like': 0.55}]
```

**Windows PowerShell** · `demo_v1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add fastapi uvicorn httpx
Resolved 133 packages in 200ms
Installed 3 packages in 46ms
 + fastapi==0.165.0
 + starlette==1.10.0
```

**uvicorn** · `demo_uvicorn`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run uvicorn cinebot.api:app --reload
INFO:     Will watch for changes in these directories: ['C:\\Users\\leo\\curso-python-ia
\\cinebot']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [22468] using WatchFiles
INFO:     Started server process [27624]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     127.0.0.1:61896 - "GET /health HTTP/1.1" 200 OK
```

**Windows PowerShell** · `demo_uvicorn`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
200 {'status': 'ok'}
```

**Windows PowerShell** · `demo_movies_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
200 {'movie_id': 42, 'title': 'The Secret Bridge', 'year': 2024, 'genre': 'Comedy', 'rat
ing': 5.8}
404 {'detail': 'Movie not found'}
422 {'detail': [{'type': 'int_parsing', 'loc': ['path', 'movie_id'], 'msg': 'Input shoul
d be a valid integer, unable to parse string as an integer', 'input': 'abc'}]}
```

**Windows PowerShell** · `demo_recommend_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
200 [{'movie_id': 3798, 'title': 'The Train in Berlin', 'year': 2010, 'genre': 'Thriller
', 'rating': 7.0, 'like': 0.56}, {'movie_id': 4528, 'title': 'The Forbidden Bridge', 'ye
ar': 2016, 'genre': 'Thriller', 'rating': 7.0, 'like': 0.53}, {'movie_id': 260, 'title':
 'The Eternal Train', 'year': 2024, 'genre': 'Thriller', 'rating': 7.0, 'like': 0.55}]
422 {'detail': [{'type': 'less_than_equal', 'loc': ['body', 'k'], 'msg': 'Input should b
e less than or equal to 10', 'input': 50, 'ctx': {'le': 10}}]}
['Alma and the Border', 'Alma and the Bridge', 'Alma and the City']
```

**Windows PowerShell** · `demo_ask`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
200 {'answer': 'People generally think highly of "The Codex in the Fog", with many prais
ing its engaging pacing, impressive cinematography, and strong script.', 'sources': ['Th
e Codex in the Fog', 'The Codex and the Moon', 'The Codex and the Fire', 'The River in t
he Fog']}
21.8 s
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_api.py
200 {'answer': 'People generally think highly of "The Codex in the Fog", with many prais
ing its engaging pacing, impressive cinematography, and strong script.', 'sources': ['Th
e Codex in the Fog', 'The Codex and the Moon', 'The Codex and the Fire', 'The River in t
he Fog']}
0.7 s
```

**Windows PowerShell** · `conversacion_medida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python bench.py
50 requests in 1.69 s: 34 ms each
```

**Windows PowerShell** · `conversacion_lifespan`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python bench.py
50 requests in 0.44 s: 9 ms each
```

**Windows PowerShell** · `ejercicio_pytest`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest tests/test_api.py -v
tests/test_api.py::test_health PASSED                    [ 33%]
tests/test_api.py::test_unknown_movie PASSED             [ 66%]
tests/test_api.py::test_bad_request PASSED               [100%]
====================== 3 passed in 9.34s ======================
```
