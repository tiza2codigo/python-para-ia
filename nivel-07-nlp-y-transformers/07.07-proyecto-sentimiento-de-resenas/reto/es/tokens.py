from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B")

def estimate_tokens(text):
    return round(len(text.split()) * 1.3)

texts = [
    "La interpretación tiene altibajos. Me encantó el guion. Un diez.",
    "El final está bien, aunque no sorprende. El ritmo me dejó frío.",
]
for text in texts:
    words = len(text.split())
    real = len(tokenizer(text)["input_ids"])
    print(f"{words} palabras  estimados {estimate_tokens(text)}  reales {real}")
