# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**Windows PowerShell** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Mi colección: 3 películas
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Salir
Opción: 4
1. Coco (2017) · 10
2. Regreso al futuro (1985) · 9
3. Matrix (1999) · 9
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Salir
Opción: 5
¡Hasta pronto!
```

**Windows PowerShell** · `error_lista`

```text
ValueError: mutable default <class 'list'> for field movies
is not allowed: use default_factory
```

**Windows PowerShell** · `prueba_models`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run demo.py
Mis favoritas: 3 películas
Regreso al futuro (1985) · 9.1
Matrix (1999) · 8.7
```

**Windows PowerShell** · `storage_save`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run demo.py
Al empezar: 0
Al terminar: 1
PS C:\Users\leo\curso-python-ia\cinebot> uv run demo.py
Al empezar: 1
Al terminar: 2
```

**Windows PowerShell** · `sesion1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Mi colección: 0 películas
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Salir
Opción: 1
Título: Regreso al futuro
Año: 1985
Nota (0-10): 9
Añadida: Regreso al futuro
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Salir
Opción: 1
Título: Coco
Año: dos mil diecisiete
Escribe un número entero.
Año: 2017
Nota (0-10): 8
Añadida: Coco
```

**Windows PowerShell** · `sesion2`

```text
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Salir
Opción: 2
1. Regreso al futuro (1985) · 9
2. Coco (2017) · 8
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Salir
Opción: 5
¡Hasta pronto!
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Mi colección: 2 películas
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Salir
Opción: 1
Título: Matrix
Año: 1999
Nota (0-10): 11
Tiene que estar entre 0 y 10.
Nota (0-10): 9
Añadida: Matrix
```

**Windows PowerShell** · `sesion3`

```text
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Salir
Opción: 3
1. Regreso al futuro (1985) · 9
2. Coco (2017) · 8
3. Matrix (1999) · 9
¿Cuál? 2
Nueva nota (0-10): 10
Coco: 10
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Salir
Opción: 4
1. Coco (2017) · 10
2. Regreso al futuro (1985) · 9
3. Matrix (1999) · 9
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Salir
Opción: 5
¡Hasta pronto!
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
json.decoder.JSONDecodeError: Expecting ',' delimiter: line 5 column 5 (char 61)
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Mi colección: 3 películas
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Salir
Opción: 5
¡Hasta pronto!
```
