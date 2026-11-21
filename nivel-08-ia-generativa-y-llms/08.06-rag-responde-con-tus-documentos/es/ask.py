import sys
import ollama

question = sys.argv[1]
response = ollama.chat(
    model="qwen3:1.7b", think=False,
    messages=[{"role": "user", "content": question}],
    options={"temperature": 0, "seed": 42, "num_predict": 400})
print(response.message.content)
