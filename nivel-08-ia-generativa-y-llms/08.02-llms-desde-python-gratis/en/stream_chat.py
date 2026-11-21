import ollama

messages = [
    {"role": "system", "content": "You are CineBot. Answer in two sentences."},
    {"role": "user", "content": "What movie should I watch with my grandma?"},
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
