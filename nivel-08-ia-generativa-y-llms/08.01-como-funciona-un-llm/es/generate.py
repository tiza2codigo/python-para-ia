from transformers import AutoModelForCausalLM, AutoTokenizer, set_seed

name = "Qwen/Qwen2.5-0.5B"
tokenizer = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

text = "La película favorita de Ana es"
inputs = tokenizer(text, return_tensors="pt")
start = inputs["input_ids"].shape[1]

for temperature in [0.2, 1.2]:
    set_seed(42)
    outputs = model.generate(**inputs, do_sample=True, temperature=temperature,
                             max_new_tokens=15, num_return_sequences=3)
    print("temperatura", temperature)
    for out in outputs:
        new = tokenizer.decode(out[start:], skip_special_tokens=True)
        print("  …" + new.replace("\n", " "))
