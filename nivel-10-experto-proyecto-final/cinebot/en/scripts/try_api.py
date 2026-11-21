import httpx

api = httpx.Client(base_url="http://localhost:8000", timeout=60)
print(api.get("/health").json())
print(api.get("/movies/1").json())
body = {"title": "The Codex in the Fog", "k": 3, "min_rating": 7}
for movie in api.post("/recommend", json=body).json():
    print(movie["title"], movie["rating"])
for question in ["The best horror movies", "Hi"]:
    print(api.post("/ask", json={"question": question}).json()["answer"])
