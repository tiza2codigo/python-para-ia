import httpx

api = httpx.Client(base_url="http://localhost:8000")
for question in ["The best horror movies", "A comedy, please", "Any horror?"]:
    print(api.post("/ask", json={"question": question}).json()["answer"])
