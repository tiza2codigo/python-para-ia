questions = [
    {"question": "¿En qué año se estrenó Titanic?",
     "options": ["1987", "1997", "2007"],
     "answer": 2},
    {"question": "¿Quién dirigió Tiburón?",
     "options": ["Steven Spielberg", "George Lucas", "Ridley Scott"],
     "answer": 1},
    {"question": "¿A qué año viaja Marty en Regreso al futuro?",
     "options": ["1955", "1965", "1985"],
     "answer": 1},
    {"question": "¿Qué estudio hizo Toy Story?",
     "options": ["DreamWorks", "Ghibli", "Pixar"],
     "answer": 3},
    {"question": "¿Cómo se llama el padre de Simba?",
     "options": ["Scar", "Mufasa", "Rafiki"],
     "answer": 2},
]


def ask(q: dict) -> bool:
    """Muestra una pregunta y devuelve True si se acierta."""
    print(q["question"])
    for number, option in enumerate(q["options"], start=1):
        print(f"  {number}. {option}")
    reply = input("Tu respuesta: ").strip()
    return reply == q["answer"]


print(ask(questions[0]))
