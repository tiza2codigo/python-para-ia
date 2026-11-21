# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `.gitignore` (from line 9) · `env`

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
    "latitude": 40.71,
    "longitude": -74.01,
    "current": "temperature_2m",
    "temperature_unit": "fahrenheit",
}

response = httpx.get(URL, params=params)
print(response.status_code)
data = response.json()
print(data["current"])
print("New York:", data["current"]["temperature_2m"], "°F")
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
        "temperature_unit": "fahrenheit",
    }
    try:
        response = httpx.get(URL, params=params, timeout=10)
        response.raise_for_status()
    except httpx.HTTPError as error:
        print("Couldn't get the weather:", type(error).__name__)
        return None
    return response.json()["current"]["temperature_2m"]


print("New York:", get_temperature(40.71, -74.01), "°F")
print("Chicago:", get_temperature(41.88, -87.63), "°F")
```
