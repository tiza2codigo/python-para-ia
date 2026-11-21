import pandas as pd
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B")

for lang in ["en", "es"]:
    synopses = pd.read_csv(f"data/{lang}/synopses.csv")["synopsis"]
    text = " ".join(synopses.head(1000))
    words = len(text.split())
    tokens = len(tokenizer(text)["input_ids"])
    per_word = tokens / words
    print(f"{lang}: {words} words, {tokens} tokens, {per_word:.2f} per word")
    print(f"    about {8000 / per_word:.0f} words fit in 8,000 tokens")
