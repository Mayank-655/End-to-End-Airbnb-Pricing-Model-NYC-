from __future__ import annotations

from pathlib import Path
from typing import Tuple

import joblib
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.base import RegressorMixin
import pandas as pd


def train_random_forest(
    X_train: pd.DataFrame,
    y_train: pd.Series,
    n_estimators: int = 200,
    max_depth: int | None = None,
    random_state: int = 42,
) -> RegressorMixin:
    """
    Train a simple RandomForest regressor for price prediction.
    """
    model = RandomForestRegressor(
        n_estimators=n_estimators, max_depth=max_depth, random_state=random_state, n_jobs=-1
    )
    model.fit(X_train, y_train)
    return model


def evaluate_regressor(
    model: RegressorMixin, X_val: pd.DataFrame, y_val: pd.Series
) -> dict:
    """
    Compute common regression metrics and return them in a dict.
    """
    preds = model.predict(X_val)
    mae = mean_absolute_error(y_val, preds)
    rmse = np.sqrt(mean_squared_error(y_val, preds))
    r2 = r2_score(y_val, preds)

    return {"mae": mae, "rmse": rmse, "r2": r2}


def save_model(model: RegressorMixin, path: str | Path) -> None:
    """
    Persist a trained model to disk using joblib.
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)


def load_model(path: str | Path) -> RegressorMixin:
    """
    Load a previously saved model.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Model file not found: {path}")
    return joblib.load(path)

