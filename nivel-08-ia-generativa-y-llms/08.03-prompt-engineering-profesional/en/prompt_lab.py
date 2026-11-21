import sys
import ollama

prompt = open(sys.argv[1], encoding="utf-8").read()
response = ollama.chat(
    model="qwen3:1.7b",
    messages=[{"role": "user", "content": prompt}],
    think=False,
    options={"temperature": 0, "seed": 42, "num_predict": 300},
)
print(response.message.content)
