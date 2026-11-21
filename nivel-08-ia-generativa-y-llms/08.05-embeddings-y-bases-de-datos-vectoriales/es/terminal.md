# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `demo_instalar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add chromadb sentence-transformers
Resolved 125 packages in 458ms
Installed 50 packages in 1.38s
 + aiohappyeyeballs==2.7.1
 …
 + chromadb==1.5.9
 …
 + onnxruntime==1.32.0
 …
 + websockets==17.4
```

**terminal** · `demo_indexa_2`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python index.py
5000 sinopsis indexadas en 165 s
```

**terminal** · `demo_resultados`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python search.py
0.75  La isla rota (Ciencia ficción, 1985)
      Una abogada queda a la deriva en una nave tras perder el contacto con la Tierra
0.75  El reloj en Tokio (Ciencia ficción, 2024)
      Una abogada queda a la deriva en una nave tras perder el contacto con la Tierra
0.75  La sombra de la colina (Ciencia ficción, 2023)
      Una abogada queda a la deriva en una nave tras perder el contacto con la Tierra
0.72  La colina blanca (Ciencia ficción, 2025)
      Una abogada queda a la deriva en una nave tras perder el contacto con la Tierra
0.72  Pablo y el camino (Ciencia ficción, 2002)
      Una abogada queda a la deriva en una nave tras perder el contacto con la Tierra
```

**terminal** · `conversacion_prueba`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python keywords.py
'una nave perdida en el espacio'       0  {}
'una'                               4175  {'Drama': 979, 'Comedia': 655}
'nave'                               105  {'Ciencia ficción': 105}
'perdida'                              0  {}
'en'                                4978  {'Drama': 1058, 'Comedia': 910}
'el'                                2814  {'Drama': 803, 'Comedia': 686}
'espacio'                              0  {}
```

**terminal** · `ejercicio_solucion`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python filters.py
0.75  El reloj en Tokio (Ciencia ficción, 2024)
      Una abogada queda a la deriva en una nave tras perder el contacto con la Tierra
0.75  La sombra de la colina (Ciencia ficción, 2023)
      Una abogada queda a la deriva en una nave tras perder el contacto con la Tierra
0.72  La colina blanca (Ciencia ficción, 2025)
      Una abogada queda a la deriva en una nave tras perder el contacto con la Tierra
---
0.47  Lola y el sueño (Animación, 2005)
      Un dragón miedoso en un hotel abandonado aprende a volar con ayuda de una astro
nauta
0.46  El puente y la niebla (Animación, 1996)
      Un pequeño robot que limpia en un hotel abandonado sueña con ver las estrellas
0.46  El fuego de la colina (Animación, 2020)
      Una familia de zorros en un hotel abandonado debe mudarse cuando llegan las máq
uinas
```
