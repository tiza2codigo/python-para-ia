import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

name = "Qwen/Qwen2.5-0.5B"
tokenizer = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)
print("parameters:", model.num_parameters())
print("vocabulary:", len(tokenizer))
print("context:   ", model.config.max_position_embeddings)

text = "Ana's favorite movie is"
inputs = tokenizer(text, return_tensors="pt")
ids = inputs["input_ids"][0]
print("ids:   ", ids.tolist())
print("tokens:", [tokenizer.decode(i) for i in ids])

with torch.no_grad():
    logits = model(**inputs).logits[0, -1]
probs = torch.softmax(logits, dim=-1)
top = torch.topk(probs, 5)
for p, i in zip(top.values, top.indices):
    print(f"{tokenizer.decode(i)!r:>10} {p.item():7.2%}")
