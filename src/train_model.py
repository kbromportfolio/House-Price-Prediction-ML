"""Train and evaluate regression models for house price prediction."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


RANDOM_STATE = 42


def _load_model_data(model_ready_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame, np.ndarray, np.ndarray]:
    """Load and validate the prepared train/test feature and target data."""
    X_train = pd.read_csv(model_ready_dir / "X_train.csv")
    X_test = pd.read_csv(model_ready_dir / "X_test.csv")
    y_train_frame = pd.read_csv(model_ready_dir / "y_train.csv")
    y_test_frame = pd.read_csv(model_ready_dir / "y_test.csv")

    if X_train.empty or X_test.empty:
        raise ValueError("Training or test feature data is empty")
    if not X_train.columns.equals(X_test.columns):
        raise ValueError("Training and test feature columns do not match")
    if y_train_frame.columns.size != 1 or y_test_frame.columns.size != 1:
        raise ValueError("Target files must contain exactly one column")
    if len(X_train) != len(y_train_frame) or len(X_test) != len(y_test_frame):
        raise ValueError("Feature and target row counts do not match")
    if X_train.isna().any().any() or X_test.isna().any().any():
        raise ValueError("Model-ready feature data contains missing values")

    y_train = y_train_frame.iloc[:, 0].to_numpy()
    y_test = y_test_frame.iloc[:, 0].to_numpy()
    return X_train, X_test, y_train, y_test


def build_models(random_state: int = RANDOM_STATE) -> dict[str, object]:
    """Create the three candidate regression estimators."""
    return {
        "linear_regression": LinearRegression(),
        "decision_tree": DecisionTreeRegressor(random_state=random_state),
        "random_forest": RandomForestRegressor(
            n_estimators=100,
            random_state=random_state,
            n_jobs=-1,
        ),
    }


def evaluate_model(
    model: object,
    X_test: pd.DataFrame,
    y_test: np.ndarray,
) -> dict[str, float]:
    """Calculate held-out regression metrics for a fitted model."""
    predictions = model.predict(X_test)
    return {
        "mae": float(mean_absolute_error(y_test, predictions)),
        "rmse": float(mean_squared_error(y_test, predictions, squared=False)),
        "r2": float(r2_score(y_test, predictions)),
    }


def train_models(
    model_ready_dir: Path,
    model_output_dir: Path,
) -> tuple[pd.DataFrame, str]:
    """Fit all candidates and persist their models and comparison results."""
    X_train, X_test, y_train, y_test = _load_model_data(model_ready_dir)
    model_output_dir.mkdir(parents=True, exist_ok=True)

    rows: list[dict[str, object]] = []
    fitted_models: dict[str, object] = {}
    for name, model in build_models().items():
        model.fit(X_train, y_train)
        fitted_models[name] = model
        joblib.dump(model, model_output_dir / f"{name}.joblib")

        metrics = evaluate_model(model, X_test, y_test)
        rows.append({"model": name, **metrics})

    comparison = pd.DataFrame(rows).sort_values(
        ["rmse", "mae", "r2"],
        ascending=[True, True, False],
    )
    comparison.to_csv(model_output_dir / "model_comparison.csv", index=False)

    best_model_name = str(comparison.iloc[0]["model"])
    joblib.dump(
        fitted_models[best_model_name],
        model_output_dir / "best_model.joblib",
    )

    selected_metrics = comparison.iloc[0].to_dict()
    metrics_payload = {
        "random_state": RANDOM_STATE,
        "test_rows": int(len(y_test)),
        "models": {
            str(row["model"]): {
                "mae": float(row["mae"]),
                "rmse": float(row["rmse"]),
                "r2": float(row["r2"]),
            }
            for _, row in comparison.iterrows()
        },
        "best_model": best_model_name,
        "best_model_metrics": {
            "mae": float(selected_metrics["mae"]),
            "rmse": float(selected_metrics["rmse"]),
            "r2": float(selected_metrics["r2"]),
        },
    }
    (model_output_dir / "model_metrics.json").write_text(
        json.dumps(metrics_payload, indent=2),
        encoding="utf-8",
    )
    return comparison, best_model_name


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Train and evaluate house price regression models"
    )
    parser.add_argument(
        "--model-ready-dir",
        type=Path,
        default=project_root / "data" / "cleaned" / "model_ready",
    )
    parser.add_argument(
        "--model-output-dir",
        type=Path,
        default=project_root / "models",
    )
    args = parser.parse_args()

    comparison, best_model_name = train_models(
        args.model_ready_dir,
        args.model_output_dir,
    )
    print(comparison.to_string(index=False))
    print(f"Best model: {best_model_name}")


if __name__ == "__main__":
    main()
