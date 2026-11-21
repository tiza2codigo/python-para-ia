import time

import httpx

body = {"title": "La sombra fría", "k": 3}
with httpx.Client(base_url="http://127.0.0.1:8000") as api:
    start = time.perf_counter()
    for _ in range(50):
        api.post("/recommend", json=body)
    elapsed = time.perf_counter() - start
print(f"50 peticiones en {elapsed:.2f} s: {elapsed / 50 * 1000:.0f} ms cada una")
