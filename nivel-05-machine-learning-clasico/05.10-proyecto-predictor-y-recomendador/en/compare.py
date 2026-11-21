from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score

from cinebot.data import load_catalog
from cinebot.ml import CATEGORIES, NUMERIC, pipeline, rating_features

catalog = rating_features(load_catalog())
models = {
    "linear": LinearRegression(),
    "forest": RandomForestRegressor(random_state=42, n_jobs=4),
}
for name, model in models.items():
    pipe = pipeline(NUMERIC, CATEGORIES, model)
    scores = cross_val_score(pipe, catalog, catalog["rating"], cv=5)
    print(f"{name}: R² {scores.mean():.3f} ± {scores.std():.3f}")
