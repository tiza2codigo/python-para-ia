# Fragmentos

Código que sale en el vídeo pero no es un programa completo: partes de un archivo vistas desde una línea concreta, versiones intermedias y errores a propósito. Los programas completos están en los archivos de esta carpeta.

## `scripts/predict.py` · `ejercicio_error`

```python
import mlflow
import pandas as pd

RUN_ID = "rogue-sloth-920"  # copiado del panel
model = mlflow.sklearn.load_model(f"runs:/{RUN_ID}/model")
```
