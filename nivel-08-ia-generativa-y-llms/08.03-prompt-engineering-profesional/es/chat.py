import ollama

system = ("Eres CineBot, un recomendador de películas. "
          "Responde en una o dos frases.")
messages = [{"role": "system", "content": system}]

while True:
    text = input("Tú: ")
    if text == "salir":
        break
    messages.append({"role": "user", "content": text})
    response = ollama.chat(model="qwen3:1.7b", messages=messages, think=False,
                           options={"temperature": 0, "seed": 42})
    answer = response.message.content
    messages.append({"role": "assistant", "content": answer})
    print("CineBot:", answer)
