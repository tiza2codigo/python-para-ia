import mlflow
import pandas as pd

RUN_ID = "7cb6df71b60c47b9931e1dbec72bb9b2"  # copiado del panel
model = mlflow.sklearn.load_model(f"runs:/{RUN_ID}/model")

movie = {"duration_min": 118, "year": 2026, "budget_musd": 40.0,
         "genre": "Ciencia ficción", "country": "España",
         "director": "Emma Martínez"}
rating = model.predict(pd.DataFrame([movie]))[0]
print(f"Nota prevista: {rating:.1f}")
