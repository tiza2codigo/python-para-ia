import ollama

messages = [
    {"role": "system", "content": "You are CineBot. Answer in two sentences."},
    {"role": "user", "content": "What movie should I watch with my grandma?"},
]
response = ollama.chat(
    model="qwen3:1.7b",
    messages=messages,
    think=False,
    options={"temperature": 0, "seed": 42, "num_predict": 100},
)
print(response.message.content)
print("---")
print("input tokens: ", response.prompt_eval_count)
print("output tokens:", response.eval_count)
print(f"time: {response.total_duration / 1e9:.1f} s")
