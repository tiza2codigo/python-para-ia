# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `scripts/predict.py` · `ejercicio_error`

```python
import mlflow
import pandas as pd

RUN_ID = "ambitious-goat-54"  # copied from the dashboard
model = mlflow.sklearn.load_model(f"runs:/{RUN_ID}/model")
```
