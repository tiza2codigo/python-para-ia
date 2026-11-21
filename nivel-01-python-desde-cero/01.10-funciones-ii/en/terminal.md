# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `gancho`

```text
$ python hook.py
Red Tide
Red Tide 2023 9.0
Red Tide | 2023 | 9.0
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
    Work out the tip on a bill.

    percent is the tip rate; 10 if you leave it out.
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
Red Tide (2023) · rated 0.0
  genres: ()
  extra: {}
Silent Orbit (2024) · rated 8.4
  genres: ('sci-fi', 'drama')
  extra: {'duration': 128, 'seen': True}
```

**terminal** · `ejercicio_trampa`

```text
Red Tide (2023) · rated drama
  genres: ()
  extra: {}
Red Tide (2023) · rated 9.0
  genres: ('drama',)
  extra: {}
```
