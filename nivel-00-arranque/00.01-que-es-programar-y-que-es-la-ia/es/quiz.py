questions = [
    ("¿Un termostato con reglas fijas aprende?", "n"),
    ("¿Un filtro de spam que mejora solo aprende?", "s"),
    ("¿Un asistente de chat es un LLM?", "s"),
]
score = 0
for text, answer in questions:
    reply = input(text + " (s/n) ")
    if reply == answer:
        score += 1
print(f"Aciertos: {score} de {len(questions)}")
