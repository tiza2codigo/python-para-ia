import joblib
import numpy as np
import pandas as pd

model = joblib.load("rating.joblib")

new_movie = pd.DataFrame([{
    "duration_min": 118,
    "year": 2026,
    "log_budget": np.log(40.0),
    "genre": "Sci-Fi",
    "country": "United States",
}])
print("Predicted rating:", model.predict(new_movie).round(2))
