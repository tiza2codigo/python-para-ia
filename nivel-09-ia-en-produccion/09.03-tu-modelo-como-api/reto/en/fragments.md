# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `prueba_reto`

```python
import httpx

params = {"genre": "Comedy", "min_rating": 8.5}
movies = httpx.get("http://localhost:8000/movies", params=params).json()
print(movies[0])
for movie in movies:
    print(movie["title"], movie["year"], movie["rating"])
```
