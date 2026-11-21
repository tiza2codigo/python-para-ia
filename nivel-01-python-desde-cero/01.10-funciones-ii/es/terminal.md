# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `gancho`

```text
$ python hook.py
Marea roja
Marea roja 2023 9.0
Marea roja | 2023 | 9.0
```

**terminal** · `presentacion`

```text
$ python is_allowed.py
True
False
True
```

**terminal** · `nombre`

```text
$ python tip.py
    def tip(percent=10, total):
                        ^^^^^
SyntaxError: parameter without a default follows parameter with a default
```

**terminal** · `ambito`

```text
$ python tip.py
    print(result)
          ^^^^^^
NameError: name 'result' is not defined
```

**terminal** · `demo_ayuda`

```text
$ python tools.py
4.0
6.0
8.0
1 h 52 min
Help on function tip in module __main__:

tip(total: float, percent: float = 10) -> float
    Calcula la propina de una cuenta.

    percent es el porcentaje; si no lo das, el 10.
```

**terminal** · `demo_print`

```text
>>> help(print)
Help on built-in function print in module builtins:

print(*args, sep=' ', end='\n', file=None, flush=False)
    Prints the values to a stream, or to sys.stdout by default.

    sep
      string inserted between values, default a space.
    end
      string appended after the last value, default a newline.
```

**terminal** · `ejercicio_terminal`

```text
$ python movie_card.py
Marea roja (2023) · nota 0.0
  géneros: ()
  extra: {}
Órbita silenciosa (2024) · nota 8.4
  géneros: ('ciencia ficción', 'drama')
  extra: {'duration': 128, 'seen': True}
```

**terminal** · `ejercicio_trampa`

```text
Marea roja (2023) · nota drama
  géneros: ()
  extra: {}
Marea roja (2023) · nota 9.0
  géneros: ('drama',)
  extra: {}
```
