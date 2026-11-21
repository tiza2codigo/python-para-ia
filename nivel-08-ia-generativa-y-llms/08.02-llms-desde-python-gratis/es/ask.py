import time

import ollama


def ask(prompt, model="qwen3:1.7b"):
    start = time.perf_counter()
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        think=False,
        options={"temperature": 0, "seed": 42, "num_predict": 80},
    )
    seconds = time.perf_counter() - start
    return response.message.content, seconds


text, seconds = ask("¿Quién dirigió Regreso al futuro? Responde en una frase.")
print(f"[{seconds:.1f} s] {text}")

prompt = "Tres películas de animación para ver en familia. Solo los títulos."
text, seconds = ask(prompt, "llama3.2:3b")
print(f"[{seconds:.1f} s] {text}")
