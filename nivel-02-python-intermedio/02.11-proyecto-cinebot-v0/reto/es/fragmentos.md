# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `reto`

```python
import numpy as np

rng = np.random.default_rng(42)
d = rng.integers(80, 181, 1_000_000)
print((d / 60).mean())
print(d.sum() / 60)
```
