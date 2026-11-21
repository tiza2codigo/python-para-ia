# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `gancho`

```text
1. **El sueño de Teo** (1960) - Rating: 9.5
2. **La isla del planeta** (1975) - Rating: 9.4
…
```

**esquema (resumido)** · `esquema`

```text
{"type": "object",
 "properties": {
   "sentiment": {"type": "string",
                 "enum": ["positive", "negative", "neutral"]},
   "keywords": {"type": "array",
                "items": {"type": "string"}}},
 "required": ["sentiment", "keywords"]}
```

**terminal** · `demo1_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python structured.py
positive ['emocionado', 'imprescindible', 'banda sonora', 'me emocionó…
positive ['interpretación', 'mejor que he visto este año', 'montaje', …
positive ['bande sonora', 'montaje', 'emocionar', 'pasar la tarde', …
```

**terminal** · `demo1_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python structured.py
positive ['emocionar', 'imprescindible', 'banda sonora']
positive ['interpretación', 'mejor que he visto este año', 'montaje no está mal']
positive ['bande sonora', 'montaje', 'emocionar']
```

**terminal** · `demo2_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python tools.py
Pide: search_catalog {'genre': 'Ciencia ficción', 'min_rating': 8}
Resultado: [{"title":"El sueño de Teo","year":1960,"rating":9.5},{"title":"La…
¡Claro! Aquí tienes una lista de películas de ciencia ficción con un rating…

1. **El sueño de Teo** (1960) - Rating: 9.5
   *Un clásico de la ciencia ficción, con una trama fascinante sobre el…

2. **La isla del planeta** (1975) - Rating: 9.4
   *Un filme de gran calidad, con una narrativa innovadora y una dirección…
…
```

**terminal** · `ejercicio_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python cinebot_tools.py
Pide: search_catalog {'genre': 'Animación', 'min_rating': 9}
Pide: get_movie {'title': 'El sueño de Teo'}
**Quién dirige "El sueño de Teo":**
El filme "El sueño de Teo" es dirigido por **Maya Vidal**.
**Duración de la película:**
La película dura **126 minutos**.
**Películas de animación con un 9 o más en la calificación:**
- **El puente de la costa** (2014) - Calificación: 9.6
- **La ciudad prohibida** (1960) - Calificación: 9.1
- **El códice en la niebla** (2003) - Calificación: 9.1
- **El sueño de Teo** (1960) - Calificación: 9.5
…
```
