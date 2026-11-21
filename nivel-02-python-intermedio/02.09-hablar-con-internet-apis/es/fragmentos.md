# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `.gitignore` (desde la línea 9) · `env`

```text
# Virtual environments
.venv
.env
```

## `weather.py` · `demo_codigo`

```python
import httpx

URL = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 40.42,
    "longitude": -3.70,
    "current": "temperature_2m",
    "temperature_unit": "celsius",
}

response = httpx.get(URL, params=params)
print(response.status_code)
data = response.json()
print(data["current"])
print("Madrid:", data["current"]["temperature_2m"], "°C")
```

## `temperature.py` · `ejercicio_codigo`

```python
import httpx

URL = "https://api.open-meteo.com/v1/forecast"


def get_temperature(lat, lon):
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m",
        "temperature_unit": "celsius",
    }
    try:
        response = httpx.get(URL, params=params, timeout=10)
        response.raise_for_status()
    except httpx.HTTPError as error:
        print("No he podido consultar el tiempo:", type(error).__name__)
        return None
    return response.json()["current"]["temperature_2m"]


print("Madrid:", get_temperature(40.42, -3.70), "°C")
print("Sevilla:", get_temperature(37.39, -5.98), "°C")
```
