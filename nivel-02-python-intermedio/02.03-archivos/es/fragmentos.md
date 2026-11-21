# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `modes.py` · `modo_w`

```python
from pathlib import Path

path = Path("log.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write("Matrix\n")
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
