import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

movies = pd.read_csv("data/movies.csv")
likes = pd.read_csv("data/leo_likes.csv")
data = likes.merge(movies, on="movie_id")
features = ["genre", "rating", "duration_min", "year"]
X = pd.get_dummies(data[features], columns=["genre"])
y = data["liked"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)
model = LogisticRegression(max_iter=5000).fit(X_train, y_train)

i = 3
print(data.loc[X_test.index[i], "title"])
x = X_test.iloc[i].to_numpy(dtype=float)
z = x @ model.coef_[0] + model.intercept_[0]
print("z:", round(z, 3))
print("by hand:", round(1 / (1 + np.exp(-z)), 4))
print("predict_proba:", round(model.predict_proba(X_test.iloc[[i]])[0, 1], 4))
