import time

import numpy as np
import pandas as pd
import polars as pl

rng = np.random.default_rng(42)
small = pd.read_csv("data/review_sentiment.csv")[["movie_id", "stars"]]
big = pd.DataFrame({"movie_id": rng.integers(1, 5001, 20_000_000),
                    "stars": rng.integers(1, 6, 20_000_000)})

for name, data in [("6.000 filas", small), ("20 millones", big)]:
    start = time.perf_counter()
    data.groupby("movie_id")["stars"].mean()
    pandas_time = time.perf_counter() - start
    table = pl.from_pandas(data)
    start = time.perf_counter()
    table.group_by("movie_id").agg(pl.col("stars").mean())
    polars_time = time.perf_counter() - start
    print(f"{name}: pandas {pandas_time:.4f} s · Polars {polars_time:.4f} s")
