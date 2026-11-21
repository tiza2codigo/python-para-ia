import httpx

URL = "https://api.open-meteo.com/v1/forecastt"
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
