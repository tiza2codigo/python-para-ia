# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `safe_average.py` · `ejercicio_solucion`

```python
def safe_average(ratings):
    try:
        return sum(ratings) / len(ratings)
    except ZeroDivisionError:
        return None

print(safe_average([7.5, 9.0, 6.5, 8.0, 9.5]))
print(safe_average([]))
```
