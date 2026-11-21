import ollama
messages = [
    {"role": "system", "content": "You are CineBot. Answer in English."},
    {"role": "user", "content": "Recommend a sci-fi movie and explain "
                                "why in three sentences."},
]
speeds = {}
for device, num_gpu in [("CPU", 0), ("GPU", 99)]:
    options = {"num_gpu": num_gpu, "temperature": 0, "seed": 42, "num_predict": 120}
    r = ollama.chat("qwen3:1.7b", messages, options=options, think=False)
    speeds[device] = r.eval_count / (r.eval_duration / 1e9)
    print(f"{device}: {r.eval_count} tokens, {speeds[device]:.1f} tokens/s")
print(f"The GPU is {speeds['GPU'] / speeds['CPU']:.1f} times faster")
