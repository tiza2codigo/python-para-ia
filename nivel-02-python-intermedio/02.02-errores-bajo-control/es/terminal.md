# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `gancho`

```text
$ python rating.py
Nota (0-10): ocho
Traceback (most recent call last):
  ...
ValueError: could not convert string to float: 'ocho'
```

**terminal** · `gancho`

```text
$ python ask_rating.py
Nota (0-10): ocho
Eso no vale. Escribe un número del 0 al 10.
Nota (0-10): 8.5
Nota guardada: 8.5
```

**terminal** · `try_except`

```text
$ python try_basic.py
Nota: 8.5
Nota guardada: 8.5
El programa sigue.
```

**terminal** · `try_except`

```text
$ python try_basic.py
Nota: ocho
Eso no es un número.
El programa sigue.
```

**terminal** · `except_vacio`

```text
$ python bare.py
Nota: 8
Eso no es un número.
```

**terminal · con except ValueError:** · `except_vacio`

```text
$ python bare.py
Nota: 8
Traceback (most recent call last):
  ...
NameError: name 'flot' is not defined. Did you mean: 'float'?
```

**terminal** · `else_finally`

```text
$ python else_finally.py
Nota: 8.5
Nota guardada: 8.5
Pregunta terminada.
```

**terminal** · `else_finally`

```text
$ python else_finally.py
Nota: ocho
Eso no es un número.
Pregunta terminada.
```

**terminal** · `raise`

```text
$ python check.py
Traceback (most recent call last):
  File "C:\Users\leo\curso-python-ia\check.py", line 6, in <module>
    check_rating(15)
  File "C:\Users\leo\curso-python-ia\check.py", line 3, in check_rating
        raise ValueError("La nota debe ir del 0 al 10")
ValueError: La nota debe ir del 0 al 10
```

**terminal** · `demo_terminal`

```text
$ python ask_rating.py
Nota (0-10): ocho
Eso no vale. Escribe un número del 0 al 10.
Nota (0-10): 15
Eso no vale. Escribe un número del 0 al 10.
Nota (0-10): 8.5
Nota guardada: 8.5
```

**terminal** · `error_en_directo`

```text
$ python average.py
Nota (o fin): 8
Nota (o fin): ocho
Traceback (most recent call last):
  File "C:\Users\leo\curso-python-ia\average.py", line 7, in <module>
    total += float(text)
             ^^^^^^^^^^^
ValueError: could not convert string to float: 'ocho'
```

**terminal** · `arreglo`

```text
$ python average.py
Nota (o fin): 8
Nota (o fin): ocho
Eso no es un número. Prueba otra vez.
Nota (o fin): 7
Nota (o fin): fin
Notas: 2. Media: 7.5
```

**terminal** · `ejercicio_solucion`

```text
$ python safe_average.py
8.1
None
```
