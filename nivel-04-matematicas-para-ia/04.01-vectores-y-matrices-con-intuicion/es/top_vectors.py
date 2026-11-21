import pandas as pd

df = pd.read_csv("data/movies.csv")
top = df.nlargest(5, "votes")
print(top["title"].to_list())

X = top[["rating", "duration_min", "year"]].to_numpy()
print(X)

# Min-max por columnas, como en el 3.2
X_scaled = (X - X.min(axis=0)) / (X.max(axis=0) - X.min(axis=0))
print(X_scaled.round(2))
