# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `stream_chat.py` · `trozos`

```python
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
    print(chunk.message.content, end="|", flush=True)
print()
```
