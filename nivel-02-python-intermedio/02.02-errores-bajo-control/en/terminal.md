# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `gancho`

```text
$ python rating.py
Rating (0-10): eight
Traceback (most recent call last):
  ...
ValueError: could not convert string to float: 'eight'
```

**terminal** · `gancho`

```text
$ python ask_rating.py
Rating (0-10): eight
Not valid. Enter a number from 0 to 10.
Rating (0-10): 8.5
Rating saved: 8.5
```

**terminal** · `try_except`

```text
$ python try_basic.py
Rating: 8.5
Rating saved: 8.5
The program keeps going.
```

**terminal** · `try_except`

```text
$ python try_basic.py
Rating: eight
That's not a number.
The program keeps going.
```

**terminal** · `except_vacio`

```text
$ python bare.py
Rating: 8
That's not a number.
```

**terminal · with except ValueError:** · `except_vacio`

```text
$ python bare.py
Rating: 8
Traceback (most recent call last):
  ...
NameError: name 'flot' is not defined. Did you mean: 'float'?
```

**terminal** · `else_finally`

```text
$ python else_finally.py
Rating: 8.5
Rating saved: 8.5
Question done.
```

**terminal** · `else_finally`

```text
$ python else_finally.py
Rating: eight
That's not a number.
Question done.
```

**terminal** · `raise`

```text
$ python check.py
Traceback (most recent call last):
  File "C:\Users\leo\curso-python-ia\check.py", line 6, in <module>
    check_rating(15)
  File "C:\Users\leo\curso-python-ia\check.py", line 3, in check_rating
        raise ValueError("Rating must be between 0 and 10")
ValueError: Rating must be between 0 and 10
```

**terminal** · `demo_terminal`

```text
$ python ask_rating.py
Rating (0-10): eight
Not valid. Enter a number from 0 to 10.
Rating (0-10): 15
Not valid. Enter a number from 0 to 10.
Rating (0-10): 8.5
Rating saved: 8.5
```

**terminal** · `error_en_directo`

```text
$ python average.py
Rating (or done): 8
Rating (or done): eight
Traceback (most recent call last):
  File "C:\Users\leo\curso-python-ia\average.py", line 7, in <module>
    total += float(text)
             ^^^^^^^^^^^
ValueError: could not convert string to float: 'eight'
```

**terminal** · `arreglo`

```text
$ python average.py
Rating (or done): 8
Rating (or done): eight
That's not a number. Try again.
Rating (or done): 7
Rating (or done): done
Ratings: 2. Average: 7.5
```

**terminal** · `ejercicio_solucion`

```text
$ python safe_average.py
8.1
None
```
