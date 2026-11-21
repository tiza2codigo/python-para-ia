import ollama

models = ["gemma3:1b", "qwen3:1.7b", "llama3.2:3b"]
sizes = {m.model: m.size for m in ollama.list().models}
system = "You are CineBot. Answer in one or two sentences."
question = ("Catalog: The Summer of the Fire (horror, 90 min), The Train "
            "and the Fog (comedy, 211 min) and The Promise and the Memory "
            "(comedy, 110 min). I want to laugh and I only have two hours. "
            "Which one do you recommend?")
messages = [{"role": "system", "content": system},
            {"role": "user", "content": question}]
options = {"temperature": 0, "seed": 42, "num_predict": 80}

for model in models:
    r = ollama.chat(model=model, messages=messages, options=options,
                    think=False)
    speed = r.eval_count / (r.eval_duration / 1e9)
    print(f"{model:12} {sizes[model] / 1e9:.1f} GB  {speed:.0f} tokens/s")
    print("   " + r.message.content)
