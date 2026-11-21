# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Mi colección: 3 películas
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar
6 Recomendar · 7 Adivinar género · 8 Opiniones · 9 Salir
Opción: 8
Película del catálogo: El códice en la niebla
18 reseñas · 94% positivas
  «El ritmo te atrapa desde el principio. La fotografía tiene altibajos. Qué bien funciona l
a fotografía. Imprescindible.»
  «El guion está a un nivel altísimo. El reparto tiene altibajos. Salí del cine con una sonr
isa.»
```

**terminal** · `modelo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add transformers
Resolved 75 packages in 367ms
Installed 26 packages in 6.71s
 + tokenizers==0.23.3
 + transformers==5.23.0
```

**terminal** · `prueba`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_nlp.py
positive en 0.41 s
negative en 0.01 s
```

**terminal** · `clasifica`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python classify.py
6000 reseñas en 48 s
Coinciden con la etiqueta: 100.0%
```

**terminal** · `ranking`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python people.py
          reviews  positive                    title
movie_id                                            
3112           11      1.00  El invierno y el códice
2771           18      0.94   El códice en la niebla
1201           17      0.94   La herencia de la luna
1438           13      0.92         El hielo de Nora
147            13      0.92       El códice en Tokio
          reviews  positive                  title
movie_id                                          
1142           12       0.0       Irene y el sueño
3414           10       0.0  El océano de la marea
3755           10       0.0      La huella de Hugo
```

**terminal** · `sesion_1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot
Mi colección: 3 películas
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar
6 Recomendar · 7 Adivinar género · 8 Opiniones · 9 Salir
Opción: 8
Película del catálogo: El códice en la niebla
18 reseñas · 94% positivas
  «El ritmo te atrapa desde el principio. La fotografía tiene altibajos. Qué bien funciona l
a fotografía. Imprescindible.»
  «El guion está a un nivel altísimo. El reparto tiene altibajos. Salí del cine con una sonr
isa.»
```

**terminal** · `sesion_2`

```text
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar
6 Recomendar · 7 Adivinar género · 8 Opiniones · 9 Salir
Opción: 6
Película del catálogo: La tormenta y el camino
La huella de Iris (2013) · 97% · gente: 100% de 2
La señal de la memoria (2016) · 96% · gente: 100% de 1
La nueva puerta (2011) · 98% · gente: 71% de 7
La sombra en el desierto (2012) · 100% · gente: 62% de 8
El camino del bosque (2008) · 97% · gente: 53% de 19
1 Añadir · 2 Ver · 3 Valorar · 4 Mejores · 5 Buscar
6 Recomendar · 7 Adivinar género · 8 Opiniones · 9 Salir
Opción: 9
¡Hasta pronto!
```

**terminal** · `tests`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
collected 19 items

tests\test_collection.py .....                       [ 26%]
tests\test_ml.py ....                                [ 47%]
tests\test_movie.py ....                             [ 68%]
tests\test_nlp.py ..                                 [ 78%]
tests\test_storage.py ...                            [ 94%]
tests\test_vision.py .                               [100%]

=================== 19 passed in 21.75s ===================
```

**terminal** · `trampas_codigo`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python traps.py
negative  1.00  Me encantó.
positive  1.00  Me encantó. Un diez.
positive  1.00  Me dormí a los diez minutos. Imprescindible.
negative  1.00  No es que no me gustara.
positive  0.61        
positive  0.61        
```
