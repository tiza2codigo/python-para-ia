# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `errores_escritura`

```text
    print(movie["raiting"])
          ~~~~~^^^^^^^^^^^
KeyError: 'raiting'
```

**terminal** · `errores_escritura`

```text
    print(coco.raiting)
          ^^^^^^^^^^^^
AttributeError: 'Movie' object has no attribute 'raiting'. Did you mean: 'rating'?
```

**terminal** · `demo_objetos`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run movie.py
Alien (1979) · 8.5
Coco 2017
True
False
True
```

**terminal** · `demo_print`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run movie.py
Alien (1979) · 8.5
Coco 2017
True
False
True
<__main__.Movie object at 0x00000246B8B6B680>
```

**terminal** · `error_self`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run movie.py
    print(coco.is_good())
          ^^^^^^^^^^^^^^
TypeError: Movie.is_good() takes 0 positional arguments but 1 was given
```

**terminal** · `ejercicio_terminal`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run rate.py
Coco (2017) · 9.1
Traceback (most recent call last):
  File "C:\Users\leo\curso-python-ia\cinebot\rate.py", line 22, in <module>
    coco.rate(11)
  File "C:\Users\leo\curso-python-ia\cinebot\rate.py", line 15, in rate
    raise ValueError("Rating must be between 0 and 10")
ValueError: Rating must be between 0 and 10
```
