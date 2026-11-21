questions = [
    ("Does a thermostat with fixed rules learn?", "n"),
    ("Does a spam filter that improves learn?", "y"),
    ("Is a chat assistant an LLM?", "y"),
]
score = 0
for text, answer in questions:
    reply = input(text + " (y/n) ")
    if reply == answer:
        score += 1
print(f"Score: {score} out of {len(questions)}")
