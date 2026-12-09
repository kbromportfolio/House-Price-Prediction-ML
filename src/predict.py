"""Generate PM07 model evaluation and PM08 final prediction outputs."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from scipy import sparse


TARGET_COLUMN = "SalePrice"
IDENTIFIER_COLUMNS = ["Order", "PID"]


def _to_dense(values: object) -> np.ndarray:
    """Convert transformed feature output to a dense NumPy matrix."""
    if sparse.issparse(values):
        return values.toarray()
    return np.asarray(values)


def predict_unseen_properties(
    input_path: Path,
    model_output_dir: Path,
    model_ready_dir: Path,
    output_path: Path,
) -> dict[str, object]:
    """Transform unseen property records and predict their sale prices."""
    if not input_path.is_file():
        raise FileNotFoundError(f"Unseen property data not found: {input_path}")

    model_path = model_output_dir / "best_model.joblib"
    if not model_path.is_file():
        raise FileNotFoundError(
            "Best model was not found. Run python src/train_model.py first."
        )

    records = pd.read_csv(input_path)
    if records.empty:
        raise ValueError("Unseen property data is empty")

    X_train = pd.read_csv(model_ready_dir / "X_train.csv")
    model = joblib.load(model_path)
    actual = None
    if TARGET_COLUMN in records.columns:
        if records[TARGET_COLUMN].isna().any():
            raise ValueError("SalePrice contains missing values")
        actual = records[TARGET_COLUMN].to_numpy(dtype=float)

    model_ready_columns = set(X_train.columns)
    if set(records.columns).issuperset(model_ready_columns):
        X_unseen = records[list(X_train.columns)].copy()
    else:
        preprocessor_path = model_ready_dir / "preprocessor.joblib"
        if not preprocessor_path.is_file():
            raise FileNotFoundError(
                "Fitted preprocessor was not found. Run "
                "python src/feature_engineering.py first."
            )
        preprocessor = joblib.load(preprocessor_path)
        raw_features = records.drop(
            columns=[TARGET_COLUMN, *IDENTIFIER_COLUMNS],
            errors="ignore",
        )
        transformed = _to_dense(preprocessor.transform(raw_features))
        X_unseen = pd.DataFrame(transformed, columns=list(X_train.columns))

    if X_unseen.isna().any().any():
        raise ValueError("Prepared unseen property data contains missing values")

    predictions = np.asarray(model.predict(X_unseen), dtype=float)
    output = pd.DataFrame(
        {
            "record_number": np.arange(1, len(predictions) + 1),
        }
    )
    for column in IDENTIFIER_COLUMNS:
        if column in records.columns:
            output[column] = records[column].to_numpy()
    if actual is not None:
        output["actual_price"] = actual
    output["predicted_price"] = predictions
    if actual is not None:
        output["residual"] = actual - predictions
        output["absolute_error"] = np.abs(actual - predictions)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output.to_csv(output_path, index=False)

    metrics_path = model_output_dir / "model_metrics.json"
    best_model_name = "best_model"
    if metrics_path.is_file():
        best_model_name = str(
            json.loads(metrics_path.read_text(encoding="utf-8")).get(
                "best_model", "best_model"
            )
        )

    summary: dict[str, object] = {
        "model": best_model_name,
        "input_records": int(len(records)),
        "output_records": int(len(output)),
        "prediction_file": str(output_path.as_posix()),
    }
    if actual is not None:
        summary.update(
            {
                "mae": float(mean_absolute_error(actual, predictions)),
                "rmse": float(mean_squared_error(actual, predictions, squared=False)),
                "r2": float(r2_score(actual, predictions)),
            }
        )
    summary_path = output_path.with_name(
        f"{output_path.stem}_summary.json"
    )
    summary_path.write_text(
        json.dumps(summary, indent=2),
        encoding="utf-8",
    )
    return summary


def evaluate_predictions(
    model_ready_dir: Path,
    model_output_dir: Path,
    report_output_dir: Path,
) -> dict[str, object]:
    """Create a comparison summary, prediction table, and actual-vs-predicted chart."""
    X_test = pd.read_csv(model_ready_dir / "X_test.csv")
    y_test_frame = pd.read_csv(model_ready_dir / "y_test.csv")
    if X_test.empty or y_test_frame.shape[1] != 1:
        raise ValueError("Invalid held-out feature or target data")
    if len(X_test) != len(y_test_frame):
        raise ValueError("Held-out feature and target row counts do not match")

    y_test = y_test_frame.iloc[:, 0].to_numpy()
    metrics_path = model_output_dir / "model_metrics.json"
    if not metrics_path.is_file():
        raise FileNotFoundError(
            "Model metrics were not found. Run python src/train_model.py first."
        )

    metrics_payload = json.loads(metrics_path.read_text(encoding="utf-8"))
    best_model_name = str(metrics_payload["best_model"])
    best_model = joblib.load(model_output_dir / "best_model.joblib")
    predictions = np.asarray(best_model.predict(X_test), dtype=float)

    residuals = y_test - predictions
    prediction_table = pd.DataFrame(
        {
            "actual_price": y_test,
            "predicted_price": predictions,
            "residual": residuals,
            "absolute_error": np.abs(residuals),
        }
    )

    report_output_dir.mkdir(parents=True, exist_ok=True)
    prediction_table.to_csv(
        report_output_dir / "actual_vs_predicted.csv",
        index=False,
    )

    comparison = pd.DataFrame(
        [
            {"model": model_name, **model_metrics}
            for model_name, model_metrics in metrics_payload["models"].items()
        ]
    ).sort_values(["rmse", "mae", "r2"], ascending=[True, True, False])
    comparison.to_csv(model_output_dir / "model_comparison.csv", index=False)

    limits = (
        min(float(np.min(y_test)), float(np.min(predictions))),
        max(float(np.max(y_test)), float(np.max(predictions))),
    )
    fig, ax = plt.subplots(figsize=(8, 7))
    ax.scatter(y_test, predictions, alpha=0.55, edgecolors="none", color="#2878B5")
    ax.plot(limits, limits, linestyle="--", color="#C44E52", linewidth=2)
    ax.set_xlim(limits)
    ax.set_ylim(limits)
    ax.set_xlabel("Actual Sale Price")
    ax.set_ylabel("Predicted Sale Price")
    ax.set_title(f"Actual vs. Predicted Price ({best_model_name.replace('_', ' ').title()})")
    ax.grid(alpha=0.25)
    fig.tight_layout()
    figure_path = report_output_dir / "figures" / "actual_vs_predicted.png"
    figure_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(figure_path, dpi=150, bbox_inches="tight")
    plt.close(fig)

    summary = {
        "best_model": best_model_name,
        "test_rows": int(len(y_test)),
        "mae": float(mean_absolute_error(y_test, predictions)),
        "rmse": float(mean_squared_error(y_test, predictions, squared=False)),
        "r2": float(r2_score(y_test, predictions)),
        "mean_residual": float(np.mean(residuals)),
        "median_absolute_error": float(np.median(np.abs(residuals))),
        "max_absolute_error": float(np.max(np.abs(residuals))),
        "actual_vs_predicted_chart": str(figure_path.as_posix()),
        "actual_vs_predicted_data": str(
            (report_output_dir / "actual_vs_predicted.csv").as_posix()
        ),
    }
    (report_output_dir / "model_evaluation_summary.json").write_text(
        json.dumps(summary, indent=2),
        encoding="utf-8",
    )
    return summary


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Generate PM07 model evaluation and PM08 final predictions"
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
    parser.add_argument(
        "--report-output-dir",
        type=Path,
        default=project_root / "reports",
    )
    parser.add_argument(
        "--input",
        "--input-path",
        "--unseen-input",
        dest="unseen_input",
        type=Path,
        default=project_root / "data" / "cleaned" / "model_ready" / "X_test.csv",
        help="Unseen property CSV (raw/cleaned records or model-ready features)",
    )
    parser.add_argument(
        "--final-output",
        type=Path,
        default=project_root / "reports" / "final_predictions.csv",
    )
    args = parser.parse_args()

    summary = evaluate_predictions(
        args.model_ready_dir,
        args.model_output_dir,
        args.report_output_dir,
    )
    final_summary = predict_unseen_properties(
        args.unseen_input,
        args.model_output_dir,
        args.model_ready_dir,
        args.final_output,
    )
    if args.unseen_input.name == "X_test.csv":
        y_test_path = args.model_ready_dir / "y_test.csv"
        if y_test_path.is_file():
            y_test = pd.read_csv(y_test_path)
            unseen_records = pd.read_csv(args.unseen_input)
            unseen_records[TARGET_COLUMN] = y_test.iloc[:, 0].to_numpy()
            prepared_input = args.model_ready_dir / "_pm08_unseen_with_target.csv"
            unseen_records.to_csv(prepared_input, index=False)
            final_summary = predict_unseen_properties(
                prepared_input,
                args.model_output_dir,
                args.model_ready_dir,
                args.final_output,
            )
            prepared_input.unlink()

    print(json.dumps({"evaluation": summary, "final_predictions": final_summary}, indent=2))


if __name__ == "__main__":
    main()
