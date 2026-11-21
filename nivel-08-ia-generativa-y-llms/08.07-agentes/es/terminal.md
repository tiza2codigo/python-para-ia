# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `demo_marcha`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python agent.py
Paso 1: search_catalog({'genre': 'Ciencia ficción', 'min_rating': 9})
   → [{"movie_id":913,"title":"El sueño de Teo"},{"movie_id":4207,"title":"La isla …
Paso 2: get_reviews_summary({'movie_id': 913})
   → {"movie_id": 913, "reviews": 3, "positive_pct": 100}
Paso 3: get_reviews_summary({'movie_id': 4207})
   → {"movie_id": 4207, "reviews": 6, "positive_pct": 67}
Paso 4: compare_movies({'ids': [913, 4207]})
   → [{"title":"El sueño de Teo","year":1960,"rating":9.5,"votes":10596},{"title":"…
CineBot: Comparando las películas, "El sueño de Teo" tiene una nota de 9.5 y 10,596
votos, mientras que "La isla del planeta" tiene una nota de 9.4 y 15,321 votos.

Recomiendo "El sueño de Teo" por su alta calificación y popularidad.
10 mensajes en la memoria
```

**terminal** · `ejercicio_si`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python booking.py
Paso 1: book_ticket({'time': '22:00', 'title': 'El sueño de Teo'})
¿Reservo «El sueño de Teo» a las 22:00? (s/n) s
(simulación) Entrada reservada: El sueño de Teo, 22:00
   → Entrada reservada.
CineBot: ¡Gracias por tu reservación! ¡Disfruta de la película.
```

**terminal** · `ejercicio_no`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python booking.py
Paso 1: book_ticket({'time': '22:00', 'title': 'El sueño de Teo'})
¿Reservo «El sueño de Teo» a las 22:00? (s/n) n
   → La persona ha dicho que no. No se ha reservado nada.
CineBot: Lo siento, no se ha podido reservar la entrada. Por favor, intenta otra vez
o proporciona más información.

¿Quieres que te ayudé con algo más?
```
