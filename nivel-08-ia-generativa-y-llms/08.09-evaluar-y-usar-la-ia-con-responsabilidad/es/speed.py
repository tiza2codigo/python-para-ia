import ollama
messages = [
    {"role": "system", "content": "Eres CineBot. Responde en castellano."},
    {"role": "user", "content": "Recomiéndame una película de ciencia "
                                "ficción y explica por qué en tres frases."},
]
speeds = {}
for device, num_gpu in [("CPU", 0), ("GPU", 99)]:
    options = {"num_gpu": num_gpu, "temperature": 0, "seed": 42, "num_predict": 120}
    r = ollama.chat("qwen3:1.7b", messages, options=options, think=False)
    speeds[device] = r.eval_count / (r.eval_duration / 1e9)
    print(f"{device}: {r.eval_count} tokens, {speeds[device]:.1f} tokens/s")
print(f"La GPU va {speeds['GPU'] / speeds['CPU']:.1f} veces más rápido")
