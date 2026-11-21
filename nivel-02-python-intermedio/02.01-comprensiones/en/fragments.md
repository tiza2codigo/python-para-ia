# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `doble`

```python
numbers = [1, 2, 3]
doubled = [n * 2 for n in numbers]
print(doubled)
print(numbers)
```

## `print_lista`

```python
titles = ["The Matrix", "Coco", "Up"]
result = [print(t) for t in titles]
print(result)
```

## `vocab`

```python
review = "Beautiful movie and beautiful music"
words = [w.lower() for w in review.split()]
vocab = {w for w in words if len(w) > 3}
print(words)
print(len(vocab))
```

## `_datos`

```python
# My movie collection
movies = [
    {"title": "The Matrix", "year": 1999, "rating": 8.7},
    {"title": "Titanic", "year": 1997, "rating": 7.9},
    {"title": "Coco", "year": 2017, "rating": 8.4},
    {"title": "Back to the Future", "year": 1985, "rating": 9.1},
    {"title": "Alien", "year": 1979, "rating": 7.5},
    {"title": "Up", "year": 2009, "rating": 8.0},
]
```

## `quiz.py` · `_principal`

```python
print("=== MOVIE QUIZ ===\n")
hard = input("Hard mode? (y/n): ").strip().lower() == "y"
best = 0
again = "y"
while again == "y":
    score = play(hard)
    total = len(questions)
    print(f"Score: {score} out of {total}")
    print(final_message(score, total))
    if score > best:
        best = score
    print(f"High score: {best}")
    again = input("Play again? (y/n): ").strip().lower()
print("Thanks for playing!")
```
