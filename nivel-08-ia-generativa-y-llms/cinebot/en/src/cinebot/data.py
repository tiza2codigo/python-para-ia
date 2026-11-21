"""Loading CineBot's movie catalog."""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).parents[2] / "data"


def load_catalog(path: Path = DATA / "movies.csv") -> pd.DataFrame:
    """Load the catalog and add the decade and the profit."""
    df = pd.read_csv(path, parse_dates=["release_date"])
    df["decade"] = df["year"] // 10 * 10
    df["profit"] = df["revenue_musd"] - df["budget_musd"]
    return df
