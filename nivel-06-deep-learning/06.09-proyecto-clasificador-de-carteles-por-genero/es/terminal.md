# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Mi colección: 3 películas
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar · 6 Recomendar · 7 Adivinar género · 8 Salir
Opción: 7
Ruta del cartel: data/posters/scifi/0270.png
Parece Ciencia ficción, con un 82%
```

**terminal** · `uv_add`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add torch torchvision
Resolved 49 packages in 173ms
Installed 13 packages in 28.07s
 + pillow==13.0.0
 + torch==2.15.0
 + torchvision==0.29.2
```

**terminal** · `sesion`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Mi colección: 3 películas
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar · 6 Recomendar · 7 Adivinar género · 8 Salir
Opción: 7
Ruta del cartel: data/posters/scifi/0270.png
Parece Ciencia ficción, con un 82%
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar · 6 Recomendar · 7 Adivinar género · 8 Salir
Opción: 7
Ruta del cartel: data/poster/horror/0255.png
No encuentro ese archivo.
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar · 6 Recomendar · 7 Adivinar género · 8 Salir
Opción: 8
¡Hasta pronto!
```

**terminal** · `test_pytest`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
collected 17 items

tests\test_collection.py .....                       [ 29%]
tests\test_ml.py ....                                [ 52%]
tests\test_movie.py ....                             [ 76%]
tests\test_storage.py ...                            [ 94%]
tests\test_vision.py .                               [100%]

=================== 17 passed in 16.39s ===================
```

**terminal** · `conversacion_1`

```text
Ruta del cartel: leo.png
Parece Comedia, con un 71%
Ruta del cartel: ana.png
Parece Romance, con un 34%
```
