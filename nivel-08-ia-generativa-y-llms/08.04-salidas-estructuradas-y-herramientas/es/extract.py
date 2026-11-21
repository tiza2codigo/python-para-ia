import ollama
import pandas as pd

PROMPT = """Analiza la reseña de cine y responde solo con este formato:
sentimiento: positivo, negativo o neutro
palabras clave: tres palabras, separadas por comas

Ejemplo:
Reseña: El guion es flojo. La música es una maravilla.
sentimiento: neutro
palabras clave: guion, flojo, música

Reseña: """

reviews = pd.read_csv("data/review_texts.csv")
OPTIONS = {"temperature": 0, "seed": 42, "num_predict": 300}
for text in reviews.text[24:27]:
    messages = [{"role": "user", "content": PROMPT + text}]
    response = ollama.chat(model="qwen3:1.7b", messages=messages,
                           think=False, options=OPTIONS)
    print(response.message.content)
    print("---")
