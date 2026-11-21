# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `local`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
tests\test_collection.py .....                                           [ 27%]
tests\test_ml.py ....                                                    [ 50%]
tests\test_movie.py ....                                                 [ 72%]
tests\test_stats.py ..                                                   [ 83%]
tests\test_storage.py ...                                                [100%]

============================= 18 passed in 5.24s ==============================
```

**terminal** · `local`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff check
F401 [*] `json` imported but unused
 --> src\cinebot\stats.py:2:8
2 | import json
Found 1 error.
[*] 1 fixable with `--fix`.
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff check --fix
Found 1 error (1 fixed, 0 remaining).
```

**terminal** · `push`

```text
PS C:\Users\leo\curso-python-ia\cinebot> git commit -m "Añade CI: ruff y pytest en cada push"
[main 78be05d] Añade CI: ruff y pytest en cada push
 5 files changed, 16 insertions(+)
PS C:\Users\leo\curso-python-ia\cinebot> git pull --rebase
Current branch main is up to date.
PS C:\Users\leo\curso-python-ia\cinebot> git push
To https://github.com/tiza2codigo/cinebot.git
   2ccae1f..78be05d  main -> main
PS C:\Users\leo\curso-python-ia\cinebot> gh run view
X main CI · 44893091615
X test in 3s (ID 136812919770)
X Set up job
X Unable to resolve action `astral-sh/setup-uv@v10`, unable to find version `v10`
```

**terminal** · `primer_rojo`

```text
X Unable to resolve action `astral-sh/setup-uv@v10`, unable to find version `v10`
```

**terminal** · `primer_rojo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> git add .github/workflows/ci.yml
PS C:\Users\leo\curso-python-ia\cinebot> git commit -m "Fija setup-uv en la versión v10.4.0"
PS C:\Users\leo\curso-python-ia\cinebot> git push
PS C:\Users\leo\curso-python-ia\cinebot> gh run watch
  main CI · 44893170940
  test in 23s (ID 136813154497)
```

**terminal** · `olvidado`

```text
PS C:\Users\leo\curso-python-ia\cinebot> git switch -c api-tests
Switched to a new branch 'api-tests'
```

**terminal** · `olvidado`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
============================= 21 passed in 6.70s ==============================
```

**terminal** · `rojo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> gh run view 44893279144 --log-failed
    def test_health(client):
>       assert response.json()["mode"] == "light"
E       AssertionError: assert 'ollama' == 'light'
tests/test_api.py:16: AssertionError
FAILED tests/test_api.py::test_health - AssertionError: assert 'ollama' == 'light'
=================== 1 failed, 20 passed, 1 warning in 4.79s ====================
```

**terminal** · `arreglo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
============================= 21 passed in 5.21s ==============================
```

**terminal** · `a_main`

```text
PS C:\Users\leo\curso-python-ia\cinebot> git switch main
PS C:\Users\leo\curso-python-ia\cinebot> git merge api-tests
Updating 87ae231..be10643
Fast-forward
PS C:\Users\leo\curso-python-ia\cinebot> git pull --rebase
Current branch main is up to date.
PS C:\Users\leo\curso-python-ia\cinebot> git push
   87ae231..be10643  main -> main
```
