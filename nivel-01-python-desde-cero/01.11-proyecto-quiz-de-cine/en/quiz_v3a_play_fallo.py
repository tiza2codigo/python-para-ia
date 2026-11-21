questions = [
    {"question": "What year did Titanic come out?",
     "options": ["1987", "1997", "2007"],
     "answer": 2},
    {"question": "Who directed Jaws?",
     "options": ["Steven Spielberg", "George Lucas", "Ridley Scott"],
     "answer": 1},
    {"question": "What year does Marty McFly travel back to?",
     "options": ["1955", "1965", "1985"],
     "answer": 1},
    {"question": "Which studio made Toy Story?",
     "options": ["DreamWorks", "Ghibli", "Pixar"],
     "answer": 3},
    {"question": "What's the name of Simba's dad?",
     "options": ["Scar", "Mufasa", "Rafiki"],
     "answer": 2},
]


def ask(q: dict) -> bool:
    """Show a question and return True if it was answered right."""
    print(q["question"])
    for number, option in enumerate(q["options"], start=1):
        print(f"  {number}. {option}")
    reply = input("Your answer: ").strip()
    return reply == str(q["answer"])


def play() -> int:
    """Play one round and return the score."""
    score = 0
    for q in questions:
        if ask(q):
            print("Correct!\n")
            score += 1
        else:
            right = q["options"][q["answer"]]
            print(f"Wrong! It was {right}.\n")
    return score


score = play()
print(f"Score: {score} out of {len(questions)}")
