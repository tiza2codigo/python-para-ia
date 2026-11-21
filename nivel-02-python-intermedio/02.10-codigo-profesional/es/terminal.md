# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff check
All checks passed!
PS C:\Users\leo\curso-python-ia\cinebot> uv run mypy .
Success: no issues found in 6 source files
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
tests\test_movie.py ....                                                 [100%]
============================== 4 passed in 0.04s ==============================
```

**terminal** · `demo_instalar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add --dev ruff mypy pytest
Resolved 21 packages in 100ms
Installed 13 packages in 2.89s
 + mypy==2.4.1
 + pytest==9.2.0
 + ruff==0.17.6
```

**terminal** · `demo_check`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff check
I001 [*] Import block is un-sorted or un-formatted
 --> src\cinebot\stats.py:1:1
F401 [*] `os` imported but unused
 --> src\cinebot\stats.py:1:8
Found 2 errors.
[*] 2 fixable with `--fix`.
```

**terminal** · `demo_fix`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff check --fix
Found 1 error (1 fixed, 0 remaining).
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff format
1 file reformatted, 5 files left unchanged
```

**terminal** · `demo_antes_despues`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff check
All checks passed!
```

**terminal** · `demo_mypy`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run mypy .
main.py:4: error:  Argument 2 to "Movie" has incompatible type "str"; expected "int"  [arg-type]
Found 1 error in 1 file (checked 5 source files)
```

**terminal** · `demo_mypy_ok`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run mypy .
Success: no issues found in 5 source files
```

**terminal** · `demo_pytest`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
============================= test session starts =============================
collected 3 items

tests\test_movie.py ...                                                  [100%]

============================== 3 passed in 0.05s ==============================
```

**terminal** · `debate_rojo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
tests\test_movie.py ..F.                                                 [100%]

================================== FAILURES ===================================
______________________ test_recent_movie_is_not_classic _______________________

    def test_recent_movie_is_not_classic():
        coco = Movie("Coco", 2017, 8.4)
>       assert not coco.is_classic()
E       AssertionError: assert not True
E        +  where True = is_classic()
E        +    where is_classic = Movie(title='Coco', year=2017, rating=8.4).is_classic

tests\test_movie.py:11: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_movie.py::test_recent_movie_is_not_classic - AssertionError...
========================= 1 failed, 2 passed in 0.25s =========================
```

**terminal** · `ejercicio_pytest`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
============================= test session starts =============================
collected 4 items

tests\test_movie.py ....                                                 [100%]

============================== 4 passed in 0.04s ==============================
```
