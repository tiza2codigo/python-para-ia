import ollama

messages = [
    {"role": "system", "content": "Eres CineBot. Responde en dos frases."},
    {"role": "user", "content": "¿Qué película veo hoy con mi abuela?"},
]
stream = ollama.chat(
    model="qwen3:1.7b",
    messages=messages,
    think=False,
    stream=True,
    options={"temperature": 0, "seed": 42, "num_predict": 100},
)
for chunk in stream:
    print(chunk.message.content, end="", flush=True)
print()
