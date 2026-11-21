# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `uv_add`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add mlflow
Resolved 179 packages in 438ms
Prepared 1 package in 47ms
Installed 49 packages in 4.04s
  …
 + mlflow==3.18.0
 + mlflow-skinny==3.18.0
 + mlflow-tracing==3.18.0
 + sqlalchemy==2.1.9
```

**terminal** · `ejecutar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/experiments.py
2026/11/21 03:02:23 INFO mlflow.utils.uv_utils: Exported 174 dependencies via uv
Successfully registered model 'rating'.
Created version '1' of model 'rating'.
{'n_estimators': 100, 'max_depth': 3} → R² 0.210 · MAE 0.654
Created version '2' of model 'rating'.
{'n_estimators': 100, 'max_depth': 5} → R² 0.264 · MAE 0.631
Created version '3' of model 'rating'.
{'n_estimators': 100, 'max_depth': 10} → R² 0.304 · MAE 0.614
Created version '4' of model 'rating'.
{'n_estimators': 100, 'max_depth': 20} → R² 0.310 · MAE 0.611
Created version '5' of model 'rating'.
{'n_estimators': 300, 'max_depth': 20} → R² 0.311 · MAE 0.611
```

**terminal** · `panel`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run mlflow ui
Backend store URI not provided. Using sqlite:///mlflow.db
Registry store URI not provided. Using backend store URI.
2026/11/21 03:05:52 INFO:     Uvicorn running on http://127.0.0.1:5000 (Press CTRL+C to quit)
```

**terminal** · `ejercicio_error`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/predict.py
Traceback (most recent call last):
  …
mlflow.exceptions.MlflowException: Run with id=rogue-sloth-920 not found
```

**terminal** · `ejercicio_predict`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/predict.py
Downloading artifacts: 100%|██████████| 5/5 [00:00<00:00, 393.94it/s]
Nota prevista: 7.4
```
