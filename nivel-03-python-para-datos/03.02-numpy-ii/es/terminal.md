# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `demo_medias`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python critics.py
(6, 3)
[7.83 7.33 8.17 8.5  8.67 6.5 ]
[8.42 6.5  8.58]
```

**terminal** · `demo_mascara`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python critics.py
(6, 3)
[7.83 7.33 8.17 8.5  8.67 6.5 ]
[8.42 6.5  8.58]
['Matrix' 'Up' 'Parásitos']
```

**terminal** · `demo_antes_despues`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python critics.py
(6, 3)
[7.83 7.33 8.17 8.5  8.67 6.5 ]
[8.42 6.5  8.58]
['Matrix' 'Up' 'Parásitos']
[[8.5 6.  9. ]
 [8.  6.5 7.5]
 [9.  7.  8.5]
 [8.5 7.5 9.5]
 [9.5 7.5 9. ]
 [7.  4.5 8. ]]
[[0.6  0.5  0.75]
 [0.4  0.67 0.  ]
 [0.8  0.83 0.5 ]
 [0.6  1.   1.  ]
 [1.   1.   0.75]
 [0.   0.   0.25]]
```

**terminal** · `error_directo`

```text
 [0.   0.   0.25]]
Traceback (most recent call last):
  File "C:\Users\leo\curso-python-ia\cinebot\critics.py", line 28, in <module>
    centered = a - a.mean(axis=1)
               ~~^~~~~~~~~~~~~~~~
ValueError: operands could not be broadcast together with shapes (6,3) (6,)
```

**terminal** · `arreglo`

```text
 [0.   0.   0.25]]
[[ 0.67 -1.83  1.17]
 [ 0.67 -0.83  0.17]
 [ 0.83 -1.17  0.33]
 [ 0.   -1.    1.  ]
 [ 0.83 -1.17  0.33]
 [ 0.5  -2.    1.5 ]]
```

**terminal** · `ejercicio_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python exercise.py
Más de 7: 5
Su media: 8.28
['aprobada' 'aprobada' 'aprobada' 'suspensa' 'aprobada' 'aprobada'
 'aprobada' 'suspensa' 'aprobada' 'aprobada']
```
