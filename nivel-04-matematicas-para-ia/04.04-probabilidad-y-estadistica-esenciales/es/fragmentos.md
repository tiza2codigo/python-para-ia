# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `dice.py` · `demo_codigo`

```python
import numpy as np

rng = np.random.default_rng(42)
n_dice = 1
rolls = rng.integers(1, 7, size=(10_000, n_dice)).sum(axis=1)

values, counts = np.unique(rolls, return_counts=True)
for value, count in zip(values, counts):
    if count >= 50:
        print(f"{value:3} {'#' * (count // 50)}")

print("media:", rolls.mean().round(2), "desviación:", rolls.std().round(2))
```
