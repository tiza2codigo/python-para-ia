# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `reto_prueba`

```text
PS C:\Users\leo\curso-python-ia\cinebot> docker compose exec api printenv CINEBOT_MODE
light
PS C:\Users\leo\curso-python-ia\cinebot> docker compose exec web printenv CINEBOT_API
http://api:8000
PS C:\Users\leo\curso-python-ia\cinebot> docker run --rm cinebot-api python -c "from cinebot.config import settings; print(settings.mode)"
ollama
```
