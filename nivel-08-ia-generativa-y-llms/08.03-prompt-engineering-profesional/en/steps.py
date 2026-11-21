import ollama

problem = ("Leo watches two movies back to back, 112 and 95 minutes long, "
           "with a 15-minute break between them. He starts at 8:30 p.m. ")
endings = [
    "What time does he finish? Reply with the time only, no explanation.",
    "What time does he finish? Think step by step, then give the time.",
]
for ending in endings:
    response = ollama.chat(
        model="qwen3:1.7b",
        messages=[{"role": "user", "content": problem + ending}],
        think=False,
        options={"temperature": 0, "seed": 42, "num_predict": 400},
    )
    print(response.message.content)
    print("---")
