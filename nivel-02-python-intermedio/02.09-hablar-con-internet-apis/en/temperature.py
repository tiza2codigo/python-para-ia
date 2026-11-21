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


print("Mars:", get_temperature(200, 0), "°F")
print("Chicago:", get_temperature(41.88, -87.63), "°F")
