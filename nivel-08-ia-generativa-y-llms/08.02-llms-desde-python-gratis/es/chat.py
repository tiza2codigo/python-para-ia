import ollama

messages = [
    {"role": "system", "content": "Eres CineBot. Responde en dos frases."},
    {"role": "user", "content": "¿Qué película veo hoy con mi abuela?"},
]
response = ollama.chat(
    model="qwen3:1.7b",
    messages=messages,
    think=False,
    options={"temperature": 0, "seed": 42, "num_predict": 100},
)
print(response.message.content)
print("---")
print("tokens de entrada:", response.prompt_eval_count)
print("tokens de salida: ", response.eval_count)
print(f"tiempo: {response.total_duration / 1e9:.1f} s")
