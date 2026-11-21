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


print("Marte:", get_temperature(200, 0), "°C")
print("Sevilla:", get_temperature(37.39, -5.98), "°C")
