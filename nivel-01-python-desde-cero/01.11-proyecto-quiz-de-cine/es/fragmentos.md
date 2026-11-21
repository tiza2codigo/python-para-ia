# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `quiz.py` · `v1_datos`

```python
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

print(len(questions))
print(questions[0]["question"])
```

## `quiz.py` · `v2_ask`

```python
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
    return reply == str(q["answer"])


print(ask(questions[0]))
```

## `quiz.py` · `v4_shuffle`

```python
import random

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
    return reply == str(q["answer"])


def play() -> int:
    """Juega una partida y devuelve los aciertos."""
    random.shuffle(questions)
    score = 0
    for q in questions:
        if ask(q):
            print("¡Correcto!\n")
            score += 1
        else:
            right = q["options"][q["answer"] - 1]
            print(f"Fallo. Era {right}.\n")
    return score


score = play()
print(f"Puntuación: {score} de {len(questions)}")
```

## `quiz.py` · `v5_final`

```python
import random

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
    return reply == str(q["answer"])


def play() -> int:
    """Juega una partida y devuelve los aciertos."""
    random.shuffle(questions)
    score = 0
    for q in questions:
        if ask(q):
            print("¡Correcto!\n")
            score += 1
        else:
            right = q["options"][q["answer"] - 1]
            print(f"Fallo. Era {right}.\n")
    return score


def final_message(score: int, total: int) -> str:
    """Devuelve un mensaje según la puntuación."""
    if score == total:
        return "¡Pleno! Eres de cine."
    elif score >= total / 2:
        return "¡Muy bien! Casi de Óscar."
    else:
        return "Toca maratón de películas."


print(final_message(5, 5))
print(final_message(3, 5))
print(final_message(2, 5))
```
