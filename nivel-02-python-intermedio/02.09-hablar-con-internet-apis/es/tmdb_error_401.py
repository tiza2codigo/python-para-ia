import httpx

URL = "https://api.themoviedb.org/3/search/movie"
params = {"query": "Coco", "api_key": "a3f9c2e17b"}

response = httpx.get(URL, params=params)
print(response.status_code)
print(response.json())
