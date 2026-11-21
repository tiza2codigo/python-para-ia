# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `ratings.py` · `demo_arreglo`

```python
def average_rating(ratings):
    if len(ratings) == 0:
        return 0.0
    return sum(ratings) / len(ratings)

future = [9, 8, 10, 7]   # Back to the Future
orbit = [6, 7, 5]        # Silent Orbit
print(average_rating(future))
print(average_rating(orbit))
print(average_rating([]))
```
