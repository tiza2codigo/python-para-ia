import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from cinebot.data import load_catalog

df = load_catalog()
df["log_budget"] = np.log(df["budget_musd"])
X = df[["log_budget", "duration_min", "year"]]
y = df["rating"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

tree = DecisionTreeRegressor(random_state=42)
tree.fit(X_train, y_train)
print("Entrenamiento:", round(tree.score(X_train, y_train), 3))
print("Test:", round(tree.score(X_test, y_test), 3))
