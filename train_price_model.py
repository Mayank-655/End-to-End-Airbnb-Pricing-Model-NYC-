"""
Simple command‑line entrypoint to train and evaluate a price prediction model
on the NYC Airbnb dataset.

Usage (from project root):

    python train_price_model.py --csv AB_NYC_2019.csv --model models/price_model.joblib
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Allow running from project root: add src so airbnb_ds can be imported
_project_root = Path(__file__).resolve().parent
sys.path.insert(0, str(_project_root / "src"))

from airbnb_ds.data import basic_cleaning, load_airbnb_csv
from airbnb_ds.features import build_modeling_frame, train_val_split
from airbnb_ds.model import evaluate_regressor, save_model, train_random_forest


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train Airbnb price prediction model.")
    parser.add_argument(
        "--csv",
        type=str,
        default="AB_NYC_2019.csv",
        help="Path to Airbnb CSV file (default: AB_NYC_2019.csv).",
    )
    parser.add_argument(
        "--model",
        type=str,
        default="models/price_model.joblib",
        help="Path to save trained model (default: models/price_model.joblib).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    csv_path = Path(args.csv)
    print(f"📁 Loading data from {csv_path} ...")
    df = load_airbnb_csv(csv_path)
    df = basic_cleaning(df)

    print("🧱 Building feature matrix and target...")
    X, y = build_modeling_frame(df)
    X_train, X_val, y_train, y_val = train_val_split(X, y)

    print("🌲 Training RandomForestRegressor...")
    model = train_random_forest(X_train, y_train)

    print("📊 Evaluating model...")
    metrics = evaluate_regressor(model, X_val, y_val)
    print(
        f"Results - MAE: {metrics['mae']:.2f}, "
        f"RMSE: {metrics['rmse']:.2f}, R^2: {metrics['r2']:.3f}"
    )

    print(f"💾 Saving model to {args.model} ...")
    save_model(model, args.model)
    print("✅ Training complete.")


if __name__ == "__main__":
    main()

