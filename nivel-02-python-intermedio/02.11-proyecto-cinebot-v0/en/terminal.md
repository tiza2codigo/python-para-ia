# In the terminal

The commands and real outputs shown in the video, in order.

**Windows PowerShell** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
My collection: 3 movies
1 Add · 2 List · 3 Rate · 4 Best · 5 Quit
Option: 4
1. Coco (2017) · 10
2. Back to the Future (1985) · 9
3. The Matrix (1999) · 9
1 Add · 2 List · 3 Rate · 4 Best · 5 Quit
Option: 5
See you soon!
```

**Windows PowerShell** · `error_lista`

```text
ValueError: mutable default <class 'list'> for field movies
is not allowed: use default_factory
```

**Windows PowerShell** · `prueba_models`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run demo.py
My favorites: 3 movies
Back to the Future (1985) · 9.1
The Matrix (1999) · 8.7
```

**Windows PowerShell** · `storage_save`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run demo.py
At start: 0
At end: 1
PS C:\Users\leo\curso-python-ia\cinebot> uv run demo.py
At start: 1
At end: 2
```

**Windows PowerShell** · `sesion1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
My collection: 0 movies
1 Add · 2 List · 3 Rate · 4 Best · 5 Quit
Option: 1
Title: Back to the Future
Year: 1985
Rating (0-10): 9
Added: Back to the Future
1 Add · 2 List · 3 Rate · 4 Best · 5 Quit
Option: 1
Title: Coco
Year: twenty seventeen
Please type a whole number.
Year: 2017
Rating (0-10): 8
Added: Coco
```

**Windows PowerShell** · `sesion2`

```text
1 Add · 2 List · 3 Rate · 4 Best · 5 Quit
Option: 2
1. Back to the Future (1985) · 9
2. Coco (2017) · 8
1 Add · 2 List · 3 Rate · 4 Best · 5 Quit
Option: 5
See you soon!
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
My collection: 2 movies
1 Add · 2 List · 3 Rate · 4 Best · 5 Quit
Option: 1
Title: The Matrix
Year: 1999
Rating (0-10): 11
It has to be between 0 and 10.
Rating (0-10): 9
Added: The Matrix
```

**Windows PowerShell** · `sesion3`

```text
1 Add · 2 List · 3 Rate · 4 Best · 5 Quit
Option: 3
1. Back to the Future (1985) · 9
2. Coco (2017) · 8
3. The Matrix (1999) · 9
Which one? 2
New rating (0-10): 10
Coco: 10
1 Add · 2 List · 3 Rate · 4 Best · 5 Quit
Option: 4
1. Coco (2017) · 10
2. Back to the Future (1985) · 9
3. The Matrix (1999) · 9
1 Add · 2 List · 3 Rate · 4 Best · 5 Quit
Option: 5
See you soon!
```

**Windows PowerShell** · `ruff_pytest`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff check
F401 [*] `json` imported but unused
 --> src\cinebot\cli.py:1:8

BLE001 Do not catch blind exception: `Exception`
  --> src\cinebot\storage.py:14:12

Found 2 errors.
[*] 1 fixable with `--fix`.
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff check --fix
Found 2 errors (1 fixed, 1 remaining).
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
collected 9 items
tests\test_collection.py ...                         [ 33%]
tests\test_movie.py ....                             [ 77%]
tests\test_storage.py ..                             [100%]
==================== 9 passed in 0.03s ====================
```

**Windows PowerShell** · `ejercicio_rojo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
tests\test_collection.py ...                         [ 30%]
tests\test_movie.py ....                             [ 70%]
tests\test_storage.py ..F                            [100%]
>       with pytest.raises(ValueError):
E       Failed: DID NOT RAISE ValueError
=============== 1 failed, 9 passed in 0.10s ===============
```

**Windows PowerShell** · `verde`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
tests\test_collection.py ...                         [ 30%]
tests\test_movie.py ....                             [ 70%]
tests\test_storage.py ...                            [100%]
=================== 10 passed in 0.03s ====================
```

**Windows PowerShell** · `revisores`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff check
All checks passed!
PS C:\Users\leo\curso-python-ia\cinebot> uv run mypy src
Success: no issues found in 4 source files
```

**Windows PowerShell** · `json_roto`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Traceback (most recent call last):
json.decoder.JSONDecodeError: Expecting ',' delimiter: line 5 column 5 (char 62)
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
My collection: 3 movies
1 Add · 2 List · 3 Rate · 4 Best · 5 Quit
Option: 5
See you soon!
```
