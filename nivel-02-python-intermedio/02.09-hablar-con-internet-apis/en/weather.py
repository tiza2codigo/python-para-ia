import httpx

URL = "https://api.open-meteo.com/v1/forecastt"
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
