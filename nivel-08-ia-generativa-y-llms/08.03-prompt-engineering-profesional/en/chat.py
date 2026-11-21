import ollama

system = ("You are CineBot, a movie recommender. "
          "Answer in one or two sentences.")
messages = [{"role": "system", "content": system}]

while True:
    text = input("You: ")
    if text == "quit":
        break
    messages.append({"role": "user", "content": text})
    response = ollama.chat(model="qwen3:1.7b", messages=messages, think=False,
                           options={"temperature": 0, "seed": 42})
    answer = response.message.content
    messages.append({"role": "assistant", "content": answer})
    print("CineBot:", answer)
