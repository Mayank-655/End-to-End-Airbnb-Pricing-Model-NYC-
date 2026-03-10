from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_airbnb_csv(path: str | Path) -> pd.DataFrame:
    """
    Load the Airbnb NYC CSV file with basic type handling.

    Parameters
    ----------
    path:
        Path to the raw Airbnb CSV file (e.g. AB_NYC_2019.csv).
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")

    df = pd.read_csv(path)

    # Standardize column names to snake_case for easier modeling
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

    return df


def basic_cleaning(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply simple domain‑reasonable cleaning steps.

    - Drop exact duplicate rows
    - Remove listings with non‑positive price
    - Optionally clip extreme prices to reduce the impact of outliers
    """
    df = df.drop_duplicates().copy()

    if "price" in df.columns:
        df = df[df["price"] > 0]
        # Clip very extreme prices to a high percentile to stabilize training
        upper = df["price"].quantile(0.99)
        df["price"] = df["price"].clip(upper=upper)

    return df.reset_index(drop=True)

