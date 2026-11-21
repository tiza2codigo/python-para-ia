# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `contacts.py` · `demo_agenda`

```python
phones = {
    "Ana": "600 000 001",
    "Leo": "600 000 002",
    "Marta": "600 000 003",
}
phones["Lucía"] = "600 000 004"
print(phones["Marta"])
print(phones["Pablo"])
```

## `ratings.py` · `ejercicio_max`

```python
ratings = {
    "Órbita silenciosa": 7.4,
    "Regreso al futuro": 9.1,
    "Marea roja": 8.2,
}
print(max(ratings))
```

## `ratings.py` · `ejercicio_mejor`

```python
ratings = {
    "Órbita silenciosa": 7.4,
    "Regreso al futuro": 9.1,
    "Marea roja": 8.2,
}
best = max(ratings, key=ratings.get)
print("La mejor:", best, ratings[best])
```
