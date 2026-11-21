def play(hard: bool = False) -> int:
    """Juega una partida y devuelve la puntuación."""
    random.shuffle(questions)
    score = 0
    for q in questions:
        if ask(q):
            print("¡Correcto!\n")
            score += 1
        else:
            right = q["options"][q["answer"] - 1]
            print(f"Fallo. Era {right}.\n")
            if hard:
                score -= 1
    return score
