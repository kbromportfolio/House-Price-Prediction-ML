"""Create reusable, model-ready train and test datasets."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from scipy import sparse
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from data_preprocessing import CATEGORICAL_COLUMNS


TARGET_COLUMN = "SalePrice"
IDENTIFIER_COLUMNS = ["Order", "PID"]
TEST_SIZE = 0.2
RANDOM_STATE = 42


def _to_dense(values: object) -> np.ndarray:
    """Convert transformed feature output to a dense NumPy matrix."""
    if sparse.issparse(values):
        return values.toarray()
    return np.asarray(values)


def _get_feature_names(
    preprocessor: ColumnTransformer,
    numeric_columns: list[str],
    categorical_columns: list[str],
) -> list[str]:
    """Build transformed column names without requiring imputer name support."""
    encoder = preprocessor.named_transformers_["categorical"].named_steps["encoder"]
    if hasattr(encoder, "get_feature_names_out"):
        categorical_names = encoder.get_feature_names_out(categorical_columns)
    else:
        categorical_names = encoder.get_feature_names(categorical_columns)

    return (
        [f"numeric__{column}" for column in numeric_columns]
        + [f"categorical__{column}" for column in categorical_names]
    )


def prepare_features(
    input_path: Path,
    output_dir: Path,
    test_size: float = TEST_SIZE,
    random_state: int = RANDOM_STATE,
) -> dict[str, object]:
    """Split the cleaned data and fit feature transformations on training rows."""
    if not input_path.is_file():
        raise FileNotFoundError(f"Cleaned dataset not found: {input_path}")
    if not 0 < test_size < 1:
        raise ValueError("test_size must be greater than 0 and less than 1")

    data = pd.read_csv(input_path)
    if TARGET_COLUMN not in data.columns:
        raise ValueError(f"Required target column {TARGET_COLUMN!r} is missing")
    if data[TARGET_COLUMN].isna().any():
        raise ValueError(f"Target column {TARGET_COLUMN!r} contains missing values")
    if not pd.api.types.is_numeric_dtype(data[TARGET_COLUMN]):
        raise ValueError(f"Target column {TARGET_COLUMN!r} must be numeric")

    y = data[TARGET_COLUMN]
    X = data.drop(columns=[TARGET_COLUMN, *IDENTIFIER_COLUMNS], errors="ignore")

    categorical_columns = [
        column
        for column in X.columns
        if column in CATEGORICAL_COLUMNS
        or not pd.api.types.is_numeric_dtype(X[column])
    ]
    numeric_columns = [
        column for column in X.columns if column not in categorical_columns
    ]
    if not numeric_columns and not categorical_columns:
        raise ValueError("No feature columns remain after removing target and identifiers")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
    )

    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )
    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )
    preprocessor = ColumnTransformer(
        transformers=[
            ("numeric", numeric_pipeline, numeric_columns),
            ("categorical", categorical_pipeline, categorical_columns),
        ],
        remainder="drop",
    )

    X_train_array = _to_dense(preprocessor.fit_transform(X_train))
    X_test_array = _to_dense(preprocessor.transform(X_test))
    feature_names = _get_feature_names(
        preprocessor, numeric_columns, categorical_columns
    )

    X_train_ready = pd.DataFrame(
        X_train_array, columns=feature_names, index=X_train.index
    )
    X_test_ready = pd.DataFrame(
        X_test_array, columns=feature_names, index=X_test.index
    )

    if X_train_ready.columns.tolist() != X_test_ready.columns.tolist():
        raise ValueError("Train and test feature columns do not match")
    if X_train_ready.isna().any().any() or X_test_ready.isna().any().any():
        raise ValueError("Feature preparation left missing values")

    output_dir.mkdir(parents=True, exist_ok=True)
    X_train_ready.to_csv(output_dir / "X_train.csv", index=False)
    X_test_ready.to_csv(output_dir / "X_test.csv", index=False)
    y_train.to_frame(TARGET_COLUMN).to_csv(output_dir / "y_train.csv", index=False)
    y_test.to_frame(TARGET_COLUMN).to_csv(output_dir / "y_test.csv", index=False)
    joblib.dump(preprocessor, output_dir / "preprocessor.joblib")

    summary: dict[str, object] = {
        "input_rows": int(data.shape[0]),
        "training_rows": int(X_train_ready.shape[0]),
        "test_rows": int(X_test_ready.shape[0]),
        "numeric_input_features": len(numeric_columns),
        "categorical_input_features": len(categorical_columns),
        "encoded_feature_count": len(feature_names),
        "identifier_columns_dropped": [
            column for column in IDENTIFIER_COLUMNS if column in data.columns
        ],
        "target_column": TARGET_COLUMN,
        "test_size": test_size,
        "random_state": random_state,
        "preprocessor_fit_on_training_data_only": True,
    }
    (output_dir / "feature_metadata.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )
    return summary


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Split and prepare the cleaned Ames Housing dataset"
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=project_root / "data" / "cleaned" / "AmesHousing_cleaned.csv",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=project_root / "data" / "cleaned" / "model_ready",
    )
    parser.add_argument("--test-size", type=float, default=TEST_SIZE)
    parser.add_argument("--random-state", type=int, default=RANDOM_STATE)
    args = parser.parse_args()

    summary = prepare_features(
        args.input,
        args.output_dir,
        test_size=args.test_size,
        random_state=args.random_state,
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
