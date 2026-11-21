# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `modes.py` · `modo_w`

```python
from pathlib import Path

path = Path("log.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write("The Matrix\n")
with open(path, "w", encoding="utf-8") as f:
    f.write("Coco\n")
print(path.read_text(encoding="utf-8"))
```

## `average_csv.py` · `ejercicio_filas`

```python
import csv
from pathlib import Path

path = Path("movies.csv")
with open(path, encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print(rows[0])
```
