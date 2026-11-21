def play(hard: bool = False) -> int:
    """Play one round and return the score."""
    random.shuffle(questions)
    score = 0
    for q in questions:
        if ask(q):
            print("Correct!\n")
            score += 1
        else:
            right = q["options"][q["answer"] - 1]
            print(f"Wrong! It was {right}.\n")
            if hard:
                score -= 1
    return score
