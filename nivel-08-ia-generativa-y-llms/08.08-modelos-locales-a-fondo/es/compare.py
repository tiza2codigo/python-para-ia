import ollama

models = ["gemma3:1b", "qwen3:1.7b", "llama3.2:3b"]
sizes = {m.model: m.size for m in ollama.list().models}
system = "Eres CineBot. Responde en castellano, en una o dos frases."
question = ("Catálogo: El verano del fuego (terror, 90 min), El tren y la "
            "niebla (comedia, 211 min) y La promesa y la memoria "
            "(comedia, 110 min). Quiero reírme y solo tengo dos horas. "
            "¿Cuál me recomiendas?")
messages = [{"role": "system", "content": system},
            {"role": "user", "content": question}]
options = {"temperature": 0, "seed": 42, "num_predict": 80}

for model in models:
    r = ollama.chat(model=model, messages=messages, options=options,
                    think=False)
    speed = r.eval_count / (r.eval_duration / 1e9)
    print(f"{model:12} {sizes[model] / 1e9:.1f} GB  {speed:.0f} tokens/s")
    print("   " + r.message.content)
