import mlflow
import pandas as pd

RUN_ID = "fed979c9054a49ccac92e3b295a7d16b"  # copied from the dashboard
model = mlflow.sklearn.load_model(f"runs:/{RUN_ID}/model")

movie = {"duration_min": 118, "year": 2026, "budget_musd": 40.0,
         "genre": "Sci-Fi", "country": "United States",
         "director": "Emma Martínez"}
rating = model.predict(pd.DataFrame([movie]))[0]
print(f"Predicted rating: {rating:.1f}")
