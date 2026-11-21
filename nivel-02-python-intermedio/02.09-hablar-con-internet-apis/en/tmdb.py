import os

import httpx
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("TMDB_API_KEY")

URL = "https://api.themoviedb.org/3/search/movie"
params = {"query": "Coco", "api_key": api_key}

response = httpx.get(URL, params=params)
print(response.status_code)
