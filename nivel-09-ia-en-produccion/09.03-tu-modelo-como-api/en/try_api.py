import httpx

api = httpx.Client(base_url="http://127.0.0.1:8000")
bodies = [{"title": "The Cold Shadow", "k": 3},
          {"title": "The Cold Shadow", "k": 50}]
for body in bodies:
    response = api.post("/recommend", json=body)
    print(response.status_code, response.json())
print(api.get("/titles").json()[:3])
