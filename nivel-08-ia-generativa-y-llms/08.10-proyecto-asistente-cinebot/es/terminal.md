# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot chat
CineBot: ¡Hola! ¿Qué te apetece ver? (salir para terminar)
Tú: Hola, soy Leo. Busco una película de ciencia ficción con buena nota.
  [search_catalog({'genre': 'Ciencia ficción', 'min_rating': 8})]
CineBot: Hola Leo, te recomiendo "El sueño de Teo" (1960) con una nota de 9.5. ¿Quieres sabe
r más sobre esta película?
  fuentes: Hugo y el silencio · Operación Silencio · El sueño de Sara · Greta y la costa
```

**terminal** · `preparar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add ollama chromadb sentence-transformers
Resolved 131 packages in 300ms
Installed 56 packages in 10.12s
 + chromadb==1.5.9
 + ollama==0.6.3
 + sentence-transformers==6.3.0
```

**terminal** · `prueba_memoria`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_bot.py
Tú: Hola, soy Leo. Me encanta la ciencia ficción.
CineBot: ¿Qué película te gustaría que te mostrara? ¡Te ayudaré a encontrar una que te guste
!
Tú: ¿Cómo me llamo y qué me gusta?
CineBot: ¿Cómo te llamas? ¡Te ayudaré a encontrar una película que te guste! ¿Qué te gusta?
```

**terminal** · `prueba_memoria`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_bot.py
Tú: Hola, soy Leo. Me encanta la ciencia ficción.
CineBot: Hola Leo, ¡genial que te guste la ciencia ficción! ¿Quieres saber sobre alguna pelí
cula en particular o prefieres que te recomiende algunas clásicas del género?
Tú: ¿Cómo me llamo y qué me gusta?
CineBot: Me llamas Leo y te gusta la ciencia ficción.
```

**terminal** · `indice`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python index.py
5000 fichas en 388 s
La niebla del río (2012) · Ciencia ficción · nota 6.2
La isla rota (1985) · Ciencia ficción · nota 6.9
El laberinto de Simón (2019) · Ciencia ficción · nota 7.1
El océano salvaje (2017) · Acción · nota 5.7
```

**terminal** · `rag_ask`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_bot.py
¡Claro! Te recomiendo "La isla del planeta" (1975) con una nota de 9.4. Es una ciencia ficci
ón clásica con un montaje correcto, una banda sonora emocionante y un apartado visual impres
ionante.
Fuentes: ['El laberinto y el secreto', 'La isla del planeta', 'El códice de la promesa', 'El
 laberinto de la puerta']
```

**terminal** · `prueba_tools`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_bot.py
Herramientas: ["search_catalog({'genre': 'Ciencia ficción', 'min_rating': 5})"]
CineBot: ¡Excelentes recomendaciones! Si quieres más información sobre alguna de estas pelíc
ulas, puedo pedirte su ficha con `get_movie` y proporcionarte más detalles. ¿Te gustaría sab
er más sobre alguna de estas películas?
Herramientas: ["reviews_summary({'title': 'El códice en la niebla'})"]
CineBot: "El códice en la niebla" es una película de terror que ha recibido críticas muy pos
itivas. La mayoría de los usuarios han destacado su atmósfera tensa y sus efectos visuales i
mpresionantes. ¿Te gustaría saber más sobre esta película?
```

**terminal** · `memoria`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_bot.py
2 mensajes: ['Hola, soy Leo.']
4 mensajes: ['Hola, soy Leo.', '¿Me recomiendas una comedia?']
4 mensajes: ['¿Me recomiendas una comedia?', '¿Y una de terror?']
```

**terminal** · `sesion_1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot chat
CineBot: ¡Hola! ¿Qué te apetece ver? (salir para terminar)
Tú: Hola, soy Leo. Busco una película de ciencia ficción con buena nota.
  [search_catalog({'genre': 'Ciencia ficción', 'min_rating': 8})]
CineBot: Hola Leo, te recomiendo "El sueño de Teo" (1960) con una nota de 9.5. ¿Quieres sabe
r más sobre esta película?
  fuentes: Hugo y el silencio · Operación Silencio · El sueño de Sara · Greta y la costa
Tú: ¿Y qué opina la gente de la primera?
  [reviews_summary({'title': 'La primera memoria'})]
CineBot: No lo sé
  fuentes: El planeta de la frontera · La primera memoria · Marco y la isla · La torre de Te
o
```

**terminal** · `sesion_2`

```text
Tú: ¿Qué opina la gente de El sueño de Teo?
  [reviews_summary({'title': 'El sueño de Teo'})]
CineBot: La gente opina muy bien de "El sueño de Teo". ¿Quieres saber más?
  fuentes: El sueño del faro · El sueño de Teo · El sueño en Islandia · La carta del sueño
Tú: ¿Me recomiendas alguna parecida a El sueño de Teo?
  [similar_to({'title': 'El sueño de Teo'})]
CineBot: Leo, si te gustó "El sueño de Teo", te recomiendo ver "El faro del desierto" (1979)
 con una nota de 8.1, "El río del eco" (1968) con una nota de 8.4 y "Dario y la promesa" (19
89) con una nota de 7.8. ¿Quieres saber más sobre alguna de estas películas?
  fuentes: El sueño en Islandia · El sueño del eco · El sueño en Berlín · El sueño de Teo
Tú: salir
```

**terminal** · `bateria_resultado`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
collected 33 items

tests\test_assistant.py F.FFF.F.F.F...                   [ 42%]
tests\test_collection.py .....                           [ 57%]
tests\test_ml.py ....                                    [ 69%]
tests\test_movie.py ....                                 [ 81%]
tests\test_nlp.py ..                                     [ 87%]
tests\test_storage.py ...                                [ 96%]
tests\test_vision.py .                                   [100%]

FAILED tests/test_assistant.py::test_cinebot[scifi] - Asserti...
FAILED tests/test_assistant.py::test_cinebot[year] - Assertio...
FAILED tests/test_assistant.py::test_cinebot[rating] - Assert...
FAILED tests/test_assistant.py::test_cinebot[genre] - Asserti...
FAILED tests/test_assistant.py::test_cinebot[english] - Asser...
FAILED tests/test_assistant.py::test_cinebot[fake_1] - Assert...
FAILED tests/test_assistant.py::test_cinebot[fake_3] - Assert...
================ 7 failed, 26 passed in 15.94s ================
```
