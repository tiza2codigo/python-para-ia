# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `reto91_debug`

```text
PS C:\Users\leo\curso-python-ia\cinebot> $env:CINEBOT_LOG_LEVEL = "DEBUG"
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot chat
02:59:07 INFO cinebot.assistant: modelo llama3.2:3b, memoria de 6 mensajes
CineBot: ¡Hola! ¿Qué te apetece ver? (salir para terminar)
Tú: ¿Me recomiendas una comedia?
02:59:07 DEBUG chromadb.config: Starting component System
02:59:11 DEBUG httpcore2.connection: connect_tcp.started host='huggingface.co' port=443 …
  …
02:59:12 DEBUG cinebot.assistant: fuentes: El invierno y la estrella · Oscar y la frontera · …
02:59:12 DEBUG httpcore.http11: send_request_headers.started request=<Request [b'POST']>
02:59:12 INFO cinebot.assistant: herramienta search_catalog({'genre': 'Comedia', 'min_rating': 0})
  …
02:59:13 INFO cinebot.assistant: pregunta '¿Me recomiendas una comedia?' en 5.2 s
CineBot: Sí, te recomiendo "El tren y la niebla" (2007) con una nota de 8.8.
```

**terminal** · `reto91_warning`

```text
PS C:\Users\leo\curso-python-ia\cinebot> $env:CINEBOT_LOG_LEVEL = "WARNING"
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot chat
CineBot: ¡Hola! ¿Qué te apetece ver? (salir para terminar)
Tú: ¿Me recomiendas una comedia?
CineBot: Sí, te recomiendo "El tren y la niebla" (2007) con una nota de 8.8.
Tú: salir
```
