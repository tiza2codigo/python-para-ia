import ollama

problem = ("Leo ve dos películas seguidas, de 112 y 95 minutos, "
           "con 15 minutos de descanso entre ellas. Empieza a las 20:30. ")
endings = [
    "¿A qué hora termina? Responde solo con la hora, sin explicar nada.",
    "¿A qué hora termina? Piensa paso a paso y di la hora al final.",
]
for ending in endings:
    response = ollama.chat(
        model="qwen3:1.7b",
        messages=[{"role": "user", "content": problem + ending}],
        think=False,
        options={"temperature": 0, "seed": 42, "num_predict": 400},
    )
    print(response.message.content)
    print("---")
