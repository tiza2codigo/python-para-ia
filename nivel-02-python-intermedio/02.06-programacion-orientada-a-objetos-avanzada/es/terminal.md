# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run movie.py
<__main__.Movie object at 0x0000024B97522AB0>
False
```

**terminal** · `trampa`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run user.py
Ana 3
Leo 3
```

**terminal** · `str_eq`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run movie.py
Matrix (1999) · 8.7
True
```

**terminal** · `demo_prueba`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run main.py
Movie(title='Matrix', year=1999, rating=8.7)
True
False
```

**terminal** · `demo_error`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run main.py
Mis favoritas: 3 películas
3
Traceback (most recent call last):
  File "C:\Users\leo\curso-python-ia\cinebot\main.py", line 9, in <module>
    for movie in mine:
                 ^^^^
TypeError: 'Collection' object is not iterable
```

**terminal** · `demo_iter`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run main.py
Mis favoritas: 3 películas
3
Matrix 8.7
Coco 8.4
Titanic 7.9
```

**terminal** · `ejercicio_prueba`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run main.py
Friends (1994) · 10 temporadas
True
True
False
```
