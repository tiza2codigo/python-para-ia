# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `doble`

```python
numbers = [1, 2, 3]
doubled = [n * 2 for n in numbers]
print(doubled)
print(numbers)
```

## `print_lista`

```python
titles = ["Matrix", "Coco", "Up"]
result = [print(t) for t in titles]
print(result)
```

## `vocab`

```python
review = "Preciosa película y preciosa música"
words = [w.lower() for w in review.split()]
vocab = {w for w in words if len(w) > 3}
print(words)
print(len(vocab))
```

## `_datos`

```python
# Mi colección de películas
movies = [
    {"title": "Matrix", "year": 1999, "rating": 8.7},
    {"title": "Titanic", "year": 1997, "rating": 7.9},
    {"title": "Coco", "year": 2017, "rating": 8.4},
    {"title": "Regreso al futuro", "year": 1985, "rating": 9.1},
    {"title": "Alien", "year": 1979, "rating": 7.5},
    {"title": "Up", "year": 2009, "rating": 8.0},
]
```

## `quiz.py` · `_principal`

```python
print("=== QUIZ DE CINE ===\n")
hard = input("¿Modo difícil? (s/n): ").strip().lower() == "s"
best = 0
again = "s"
while again == "s":
    score = play(hard)
    total = len(questions)
    print(f"Puntuación: {score} de {total}")
    print(final_message(score, total))
    if score > best:
        best = score
    print(f"Récord: {best}")
    again = input("¿Otra partida? (s/n): ").strip().lower()
print("¡Gracias por jugar!")
```
