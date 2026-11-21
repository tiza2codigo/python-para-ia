import ollama
import pandas as pd

PROMPT = """Analyze the movie review and answer only in this format:
sentiment: positive, negative or neutral
keywords: three words, separated by commas

Example:
Review: The script is weak. The music is wonderful.
sentiment: neutral
keywords: script, weak, music

Review: """

reviews = pd.read_csv("data/review_texts.csv")
OPTIONS = {"temperature": 0, "seed": 42, "num_predict": 300}
for text in reviews.text[24:27]:
    messages = [{"role": "user", "content": PROMPT + text}]
    response = ollama.chat(model="qwen3:1.7b", messages=messages,
                           think=False, options=OPTIONS)
    print(response.message.content)
    print("---")
