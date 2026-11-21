import numpy as np
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from cinebot.data import load_catalog

df = load_catalog()
df["log_budget"] = np.log(df["budget_musd"])
X = df[["log_budget", "duration_min", "year"]]
y = df["rating"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)
print(X_train.shape, X_test.shape)

dummy = DummyRegressor()
dummy.fit(X_train, y_train)
print("Dummy:", round(dummy.score(X_test, y_test), 3))

model = LinearRegression()
model.fit(X_train, y_train)
print("Lineal:", round(model.score(X_test, y_test), 3))
print(model.predict(X_test.head(3)).round(1))
print(y_test.head(3).values)
