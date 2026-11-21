import httpx

URL = "https://api.open-meteo.com/v1/forecast"


def cinema_or_outdoors(lat, lon):
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "precipitation_sum",
        "timezone": "auto",
    }
    response = httpx.get(URL, params=params, timeout=10)
    response.raise_for_status()
    rain = response.json()["daily"]["precipitation_sum"][1]
    if rain > 1:
        return "movies"
    return "outdoors"


print(cinema_or_outdoors(40.71, -74.01))
