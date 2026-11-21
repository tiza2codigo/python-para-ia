import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

dirty = pd.read_csv("data/movies_dirty.csv")
df = dirty.drop_duplicates()
duration = df["duration_min"].str.replace(" min", "")
duration = pd.to_numeric(duration, errors="coerce")
df["duration_min"] = duration.where(duration > 0)
df["genre"] = df["genre"].str.strip().str.capitalize()
df = df[df["rating"] <= 10]

df["log_budget"] = np.log(df["budget_musd"])
X = df[["duration_min", "year", "log_budget", "genre", "country"]]
y = df["rating"]

numeric = Pipeline([
    ("impute", SimpleImputer(strategy="median")),
    ("scale", StandardScaler()),
])
prep = ColumnTransformer([
    ("num", numeric, ["duration_min", "year", "log_budget"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["genre", "country"]),
])
model = Pipeline([
    ("prep", prep),
    ("model", LinearRegression()),
])
print(cross_val_score(model, X, y, cv=5).mean().round(3))

model.fit(X, y)
joblib.dump(model, "rating.joblib")
