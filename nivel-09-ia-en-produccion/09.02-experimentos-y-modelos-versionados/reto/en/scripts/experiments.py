import time

import mlflow
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import cross_validate

from cinebot.data import load_catalog
from cinebot.ml import CATEGORIES, NUMERIC, pipeline

RUNS = [
    {"n_estimators": 100, "max_depth": 3},
    {"n_estimators": 100, "max_depth": 5},
    {"n_estimators": 100, "max_depth": 10},
    {"n_estimators": 100, "max_depth": 20},
    {"n_estimators": 300, "max_depth": 20},
]
TRUSTED = ["numpy.dtype", "sklearn.tree._tree.Tree"]

catalog = load_catalog()
y = catalog["rating"]
mlflow.set_experiment("rating")

for params in RUNS:
    with mlflow.start_run():
        mlflow.log_params(params)
        forest = RandomForestRegressor(**params, random_state=42, n_jobs=4)
        model = pipeline(NUMERIC, CATEGORIES, forest)
        scores = cross_validate(model, catalog, y, cv=5,
                                scoring=["r2", "neg_mean_absolute_error"])
        r2 = scores["test_r2"].mean()
        mae = -scores["test_neg_mean_absolute_error"].mean()
        mlflow.log_metric("r2", r2)
        mlflow.log_metric("mae", mae)
        start = time.perf_counter()
        model.fit(catalog, y)
        mlflow.log_metric("train_seconds", time.perf_counter() - start)
        mlflow.sklearn.log_model(model, name="model",
                                 registered_model_name="rating",
                                 skops_trusted_types=TRUSTED)
        print(f"{params} → R² {r2:.3f} · MAE {mae:.3f}")

runs = mlflow.search_runs(experiment_names=["rating"],
                          order_by=["metrics.train_seconds ASC"])
print(runs[["params.n_estimators", "params.max_depth",
            "metrics.r2", "metrics.train_seconds"]].round(3))
