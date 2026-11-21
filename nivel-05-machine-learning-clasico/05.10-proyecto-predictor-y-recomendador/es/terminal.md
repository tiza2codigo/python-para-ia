# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**Windows PowerShell** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Mi colección: 3 películas
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar · 6 Recomendar · 7 Salir
Opción: 6
Película del catálogo: La tormenta y el camino
La carta en el desierto (2020) · Ciencia ficción · 99%
El río de Marco (2022) · Ciencia ficción · 98%
El puente del bosque (2021) · Ciencia ficción · 98%
La huella de Iris (2013) · Ciencia ficción · 97%
La costa en el desierto (2017) · Ciencia ficción · 99%
```

**Windows PowerShell** · `compare_run`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python compare.py
lineal: R² 0.285 ± 0.017
bosque: R² 0.184 ± 0.022
PS C:\Users\leo\curso-python-ia\cinebot> uv run python compare.py
lineal: R² 0.425 ± 0.016
bosque: R² 0.298 ± 0.020
```

**Windows PowerShell** · `train1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python train.py
Nota: R² 0.425
Emma Martínez: 7.8
Lukas Becker: 6.0
```

**Windows PowerShell** · `similar_run`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python similar.py
                    title     genre  year  similarity
3946     La marea perdida  Thriller  2019       0.993
4527  El puente prohibido  Thriller  2016       0.984
259        El tren eterno  Thriller  2024       0.982
3546     El faro de Greta  Thriller  2020       0.979
3378    El faro y el tren  Thriller  2024       0.976
```

**Windows PowerShell** · `leo_run`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python train.py
Nota: R² 0.425
Leo: accuracy 0.788
Emma Martínez: 7.8
Lukas Becker: 6.0
PS C:\Users\leo\curso-python-ia\cinebot> uv run python similar.py
                    title     genre  year  similarity
3946     La marea perdida  Thriller  2019       0.993
4527  El puente prohibido  Thriller  2016       0.984
259        El tren eterno  Thriller  2024       0.982
3546     El faro de Greta  Thriller  2020       0.979
3378    El faro y el tren  Thriller  2024       0.976
                       title     genre  year  like
4527     El puente prohibido  Thriller  2016  0.53
259           El tren eterno  Thriller  2024  0.55
3378       El faro y el tren  Thriller  2024  0.63
4348     El espejo del hielo  Thriller  2021  0.56
4532  La llave y la herencia  Thriller  2019  0.63
```

**Windows PowerShell** · `sesion_leo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Mi colección: 3 películas
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar · 6 Recomendar · 7 Salir
Opción: 6
Película del catálogo: La tormenta y el camino
La carta en el desierto (2020) · Ciencia ficción · 99%
El río de Marco (2022) · Ciencia ficción · 98%
El puente del bosque (2021) · Ciencia ficción · 98%
La huella de Iris (2013) · Ciencia ficción · 97%
La costa en el desierto (2017) · Ciencia ficción · 99%
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar · 6 Recomendar · 7 Salir
Opción: 6
Película del catálogo: Matrix
No está en el catálogo.
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar · 6 Recomendar · 7 Salir
Opción: 7
¡Hasta pronto!
```

**Windows PowerShell** · `pytest`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
collected 15 items

tests\test_collection.py .....                       [ 33%]
tests\test_ml.py ...                                 [ 53%]
tests\test_movie.py ....                             [ 80%]
tests\test_storage.py ...                            [100%]

=================== 15 passed in 5.03s ====================
PS C:\Users\leo\curso-python-ia\cinebot> uv run ruff check
All checks passed!
```

**Windows PowerShell** · `vistas`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python seen.py
                   title  liked
113    La huella de Iris      1
868  El espejo del hielo      0
```

**Windows PowerShell** · `sesion_ana`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Mi colección: 3 películas
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar · 6 Recomendar · 7 Salir
Opción: 6
Película del catálogo: El río de la luna
Ninguna parecida te va a gustar.
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar · 6 Recomendar · 7 Salir
Opción: 7
¡Hasta pronto!
```

**Windows PowerShell** · `solucion`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
collected 16 items

tests\test_collection.py .....                       [ 31%]
tests\test_ml.py ....                                [ 56%]
tests\test_movie.py ....                             [ 81%]
tests\test_storage.py ...                            [100%]

=================== 16 passed in 5.78s ====================
```
