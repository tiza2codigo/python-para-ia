# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `demo_indexar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python cards.py
Película de drama: La señal de la sombra (1996), nota 7.4. Un detective retirado en
las montañas se reencuentra con el hermano al que no ve desde hace veinte años. Lo
que empieza como un juego se complica. Reseñas: El ritmo es brillante. El ritmo te
atrapa desde el principio. La volvería a ver mañana. El final es brillante. Me
encantó la dirección. El ritmo tiene altibajos. La volvería a ver mañana.
1354 fichas en 19 segundos
```

**terminal** · `demo_respuesta`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python rag.py "¿Qué película de
ciencia ficción con buenas críticas me recomiendas?"
[913] El sueño de Teo · Ciencia ficción · 9.5
[4207] La isla del planeta · Ciencia ficción · 9.4
[1825] El laberinto de la puerta · Drama · 8.0
[3468] El códice de la promesa · Ciencia ficción · 6.2
[2404] El eco de la señal · Ciencia ficción · 7.2

[913] El sueño de Teo [9.5] es una película de ciencia ficción con críticas muy
altas. [4207] La isla del planeta [9.4] también tiene críticas muy positivas. [2404]
El eco de la señal [7.2] es otra opción con críticas favorables.
```

**terminal** · `error_sin_rag`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python ask.py "Dime tres películas
de ciencia ficción del catálogo de CineBot con nota de más de 8."
Claro, aquí tienes tres películas de ciencia ficción de **CineBot** con una **nota
de más de 8**:
### 1. **"Blade Runner 2049" (2017)**
- **Nota:** 8.9/10
- **Características:** Cinebot es conocido por su calidad y profundidad, y esta…
### 2. **"Ex Machina" (2014)**
- **Nota:** 8.7/10
…
### 3. **"Arrival" (2016)**
- **Nota:** 8.6/10
…
```

**terminal** · `error_comprobar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python check.py "Blade Runner 2049"
"Ex Machina" "Arrival"
Blade Runner 2049: no está en el catálogo
Ex Machina: no está en el catálogo
Arrival: no está en el catálogo
```

**terminal** · `error_con_rag`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python rag.py "Dime tres películas
de ciencia ficción del catálogo de CineBot con nota de más de 8."
[1173] Dario y la promesa · Ciencia ficción · 7.8
[913] El sueño de Teo · Ciencia ficción · 9.5
[787] El jardín en El Cairo · Ciencia ficción · 5.6
[2404] El eco de la señal · Ciencia ficción · 7.2
[2286] El jardín en Kioto · Ciencia ficción · 6.4

[1173] Película de ciencia ficción: Dario y la promesa (1989), nota 7.8. [913]
Película de ciencia ficción: El sueño de Teo (1960), nota 9.5. [2404] Película de
ciencia ficción: El eco de la señal (1994), nota 7.2.
```

**terminal** · `error_con_rag`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python check.py "Dario y la promesa"
"El sueño de Teo" "El eco de la señal"
Dario y la promesa: [1173] Ciencia ficción · 7.8
El sueño de Teo: [913] Ciencia ficción · 9.5
El eco de la señal: [2404] Ciencia ficción · 7.2
```

**terminal** · `error_no_lo_sabe`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python rag.py "¿Qué nota tiene Blade
Runner 2049 en CineBot?"
[1615] La noche en Venecia · Ciencia ficción · 7.1
[1446] El vuelo de Hugo · Thriller · 7.8
[3704] La llave prohibida · Animación · 6.3
[522] La costa roja · Animación · 7.1
[4097] La colina de Iris · Ciencia ficción · 7.0

No se menciona la nota de Blade Runner 2049 en el contexto proporcionado.
```

**terminal** · `error_filtros`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python rag.py "Dime tres películas
de ciencia ficción del catálogo de CineBot con nota de más de 8."
[1173] Dario y la promesa · Ciencia ficción · 7.8
[913] El sueño de Teo · Ciencia ficción · 9.5
[787] El jardín en El Cairo · Ciencia ficción · 5.6
[2404] El eco de la señal · Ciencia ficción · 7.2
[2286] El jardín en Kioto · Ciencia ficción · 6.4

[1173] Película de ciencia ficción: Dario y la promesa (1989), nota 7.8. [913]
Película de ciencia ficción: El sueño de Teo (1960), nota 9.5. [2404] Película de
ciencia ficción: El eco de la señal (1994), nota 7.2.
```

**terminal** · `ejercicio_resultado`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python chunks.py
378 palabras → 13 trozos
1: La interpretación es lo peor de la película. La banda sonora cumple sin más. Para
pasar la tarde. Me encantó la interpretación. Qué bien funciona el apartado visual.
El guion está bien, aunque no sorprende. Muy recomendable. El reparto me
2: está bien, aunque no sorprende. Muy recomendable. El reparto me emocionó de
verdad. Muy recomendable. La interpretación está bien, aunque no sorprende. El
montaje está a un nivel altísimo. Ni fu ni fa. Qué bien funciona el guion. La
fotografía
k=2: Las reseñas destacan que el final es correcto y que el montaje te atrapa desde
el principio. El final es considerado como el peor de la película por algunos
críticos.
k=8: Las reseñas destacan que el final es flojísimo y no cumple con lo esperado.
Además, el final es considerado como el peor de la película.
```
