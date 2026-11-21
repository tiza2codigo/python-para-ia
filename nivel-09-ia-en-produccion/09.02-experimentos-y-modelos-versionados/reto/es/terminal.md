# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**Windows PowerShell** · `reto92_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python scripts/experiments.py
{'n_estimators': 100, 'max_depth': 3} → R² 0.210 · MAE 0.654
{'n_estimators': 100, 'max_depth': 5} → R² 0.264 · MAE 0.631
{'n_estimators': 100, 'max_depth': 10} → R² 0.304 · MAE 0.614
{'n_estimators': 100, 'max_depth': 20} → R² 0.310 · MAE 0.611
{'n_estimators': 300, 'max_depth': 20} → R² 0.311 · MAE 0.611
  params.n_estimators params.max_depth  metrics.r2  metrics.train_seconds
0                 100                3       0.210                  0.155
1                 100                5       0.264                  0.206
2                 100               10       0.304                  0.479
3                 100               20       0.310                  1.145
4                 300               20       0.311                  3.122
```
