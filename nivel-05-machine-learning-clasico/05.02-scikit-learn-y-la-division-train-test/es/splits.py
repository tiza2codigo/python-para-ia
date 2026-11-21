import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from cinebot.data import load_catalog

df = load_catalog()
df["log_budget"] = np.log(df["budget_musd"])
X = df[["log_budget", "duration_min", "year"]]
y = df["rating"]

for seed in range(10):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=seed)
    model = LinearRegression().fit(X_train, y_train)
    print(seed, round(model.score(X_test, y_test), 3))
