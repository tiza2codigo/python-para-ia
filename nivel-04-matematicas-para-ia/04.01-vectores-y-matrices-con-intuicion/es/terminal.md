# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `demo_datos`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python vectors.py
(6, 5) (5,)
[1.1 1.1 0.9 0.4 1.4]
[0.55 0.55 0.45 0.2  0.7 ]
```

**terminal** · `demo_puntuar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python vectors.py
(6, 5) (5,)
[1.1 1.1 0.9 0.4 1.4]
[0.55 0.55 0.45 0.2  0.7 ]
[1.26 1.29 0.96 1.44 1.17 0.83]
[3 1 0 4 2 5]
1.44  Mad Max: furia en la carretera
1.29  Alien
1.26  Toy Story
1.17  Coco
0.96  Titanic
0.83  El resplandor
```

**terminal** · `ejercicio_error`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python tastes.py
Traceback (most recent call last):
  File "C:\Users\leo\curso-python-ia\cinebot\tastes.py", line 18, in <module>
    scores = people @ movies
             ~~~~~~~^~~~~~~~
ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 6 is different from 5)
```

**terminal** · `ejercicio_solucion`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python tastes.py
(2, 5) (5, 6) (2, 6)
[[1.26 1.29 0.96 1.44 1.17 0.83]
 [1.31 0.68 1.72 0.96 1.53 0.49]]
[3 2]
Leo: Mad Max: furia en la carretera
Ana: Titanic
```
