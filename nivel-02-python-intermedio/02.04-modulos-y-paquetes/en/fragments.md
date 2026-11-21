# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `utils.py` · `utils`

```python
def format_duration(minutes: int) -> str:
    """Turn minutes into text like 1 h 52 min."""
    hours = minutes // 60
    rest = minutes % 60
    return f"{hours} h {rest} min"


def average(*ratings: float) -> float:
    """Return the average rating, or 0 if there are none."""
    if not ratings:
        return 0.0
    return sum(ratings) / len(ratings)


print("Test:", format_duration(112))
print("Test:", average(7, 9, 8))
```
