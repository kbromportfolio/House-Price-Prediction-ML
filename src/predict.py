"""Generate PM07 model evaluation outputs."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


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
        description="Generate PM07 model evaluation outputs"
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
    args = parser.parse_args()

    summary = evaluate_predictions(
        args.model_ready_dir,
        args.model_output_dir,
        args.report_output_dir,
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
