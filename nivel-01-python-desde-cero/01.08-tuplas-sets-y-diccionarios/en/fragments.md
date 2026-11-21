# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `contacts.py` · `demo_agenda`

```python
phones = {
    "Ana": "555-0101",
    "Leo": "555-0102",
    "Mia": "555-0103",
}
phones["Lucy"] = "555-0104"
print(phones["Mia"])
print(phones["Paul"])
```

## `ratings.py` · `ejercicio_max`

```python
ratings = {
    "Silent Orbit": 7.4,
    "Back to the Future": 9.1,
    "Red Tide": 8.2,
}
print(max(ratings))
```

## `ratings.py` · `ejercicio_mejor`

```python
ratings = {
    "Silent Orbit": 7.4,
    "Back to the Future": 9.1,
    "Red Tide": 8.2,
}
best = max(ratings, key=ratings.get)
print("Best:", best, ratings[best])
```
