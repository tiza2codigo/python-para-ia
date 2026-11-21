from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B")

def estimate_tokens(text):
    return round(len(text.split()) * 1.3)

texts = [
    "The acting has its ups and downs. I loved the script. A perfect ten.",
    "The ending is fine, if unsurprising. The pacing left me cold.",
]
for text in texts:
    words = len(text.split())
    real = len(tokenizer(text)["input_ids"])
    print(f"{words} words  estimated {estimate_tokens(text)}  real {real}")
