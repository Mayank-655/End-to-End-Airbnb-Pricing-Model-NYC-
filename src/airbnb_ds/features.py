from __future__ import annotations

from typing import Tuple

import pandas as pd
from sklearn.model_selection import train_test_split


def build_modeling_frame(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
    """
    Construct a feature matrix X and target y for price prediction.

    This is intentionally simple and readable for portfolio purposes.
    """
    if "price" not in df.columns:
        raise KeyError("Expected a 'price' column in the dataframe.")

    y = df["price"]

    candidate_features = []
    for col in [
        "minimum_nights",
        "number_of_reviews",
        "reviews_per_month",
        "calculated_host_listings_count",
        "availability_365",
    ]:
        if col in df.columns:
            candidate_features.append(col)

    # Treat some high‑cardinality categoricals as categories
    for cat_col in ["room_type", "neighbourhood_group"]:
        if cat_col in df.columns:
            df[cat_col] = df[cat_col].astype("category")
            dummies = pd.get_dummies(df[cat_col], prefix=cat_col, drop_first=True)
            df = pd.concat([df, dummies], axis=1)
            candidate_features.extend(dummies.columns.tolist())

    if not candidate_features:
        raise ValueError("No candidate features were found for modeling.")

    X = df[candidate_features]
    X = X.fillna(0.0)

    return X, y


def train_val_split(
    X: pd.DataFrame, y: pd.Series, test_size: float = 0.2, random_state: int = 42
):
    """
    Convenience wrapper around train_test_split to keep imports local.
    """
    return train_test_split(X, y, test_size=test_size, random_state=random_state)

