"""Reusable data-cleaning utilities for the house price prediction project."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd


NONE_COLUMNS = [
    "Alley",
    "Pool QC",
    "Fence",
    "Misc Feature",
    "Fireplace Qu",
    "Garage Type",
    "Garage Finish",
    "Garage Qual",
    "Garage Cond",
    "Bsmt Qual",
    "Bsmt Cond",
    "Bsmt Exposure",
    "BsmtFin Type 1",
    "BsmtFin Type 2",
    "Mas Vnr Type",
]

ZERO_COLUMNS = [
    "Mas Vnr Area",
    "BsmtFin SF 1",
    "BsmtFin SF 2",
    "Bsmt Unf SF",
    "Total Bsmt SF",
    "Bsmt Full Bath",
    "Bsmt Half Bath",
    "Garage Yr Blt",
    "Garage Cars",
    "Garage Area",
]

CATEGORICAL_COLUMNS = [
    "MS SubClass",
    "MS Zoning",
    "Street",
    "Alley",
    "Lot Shape",
    "Land Contour",
    "Utilities",
    "Lot Config",
    "Land Slope",
    "Neighborhood",
    "Condition 1",
    "Condition 2",
    "Bldg Type",
    "House Style",
    "Roof Style",
    "Roof Matl",
    "Exterior 1st",
    "Exterior 2nd",
    "Mas Vnr Type",
    "Exter Qual",
    "Exter Cond",
    "Foundation",
    "Bsmt Qual",
    "Bsmt Cond",
    "Bsmt Exposure",
    "BsmtFin Type 1",
    "BsmtFin Type 2",
    "Heating",
    "Heating QC",
    "Central Air",
    "Electrical",
    "Kitchen Qual",
    "Functional",
    "Fireplace Qu",
    "Garage Type",
    "Garage Finish",
    "Garage Qual",
    "Garage Cond",
    "Paved Drive",
    "Pool QC",
    "Fence",
    "Misc Feature",
    "Sale Type",
    "Sale Condition",
]

OUTLIER_COLUMNS = [
    "Lot Frontage",
    "Lot Area",
    "Mas Vnr Area",
    "BsmtFin SF 1",
    "BsmtFin SF 2",
    "Bsmt Unf SF",
    "Total Bsmt SF",
    "1st Flr SF",
    "2nd Flr SF",
    "Low Qual Fin SF",
    "Gr Liv Area",
    "Garage Area",
    "Wood Deck SF",
    "Open Porch SF",
    "Enclosed Porch",
    "3Ssn Porch",
    "Screen Porch",
    "Pool Area",
    "Misc Val",
]


def clean_data(
    df: pd.DataFrame,
    outlier_columns: Iterable[str] = OUTLIER_COLUMNS,
) -> tuple[pd.DataFrame, dict[str, object]]:
    """Clean the Ames Housing dataframe and return it with a cleaning summary."""
    data = df.copy()

    duplicate_count = int(data.duplicated().sum())
    data = data.drop_duplicates().copy()

    missing_before = int(data.isna().sum().sum())

    for column in NONE_COLUMNS:
        if column in data.columns:
            data[column] = data[column].fillna("None")

    for column in ZERO_COLUMNS:
        if column in data.columns:
            data[column] = data[column].fillna(0)

    for column in data.select_dtypes(include=["object", "string"]).columns:
        if data[column].isna().any():
            mode = data[column].mode(dropna=True)
            data[column] = data[column].fillna(mode.iloc[0] if not mode.empty else "Unknown")

    for column in data.select_dtypes(include=[np.number]).columns:
        if data[column].isna().any():
            data[column] = data[column].fillna(data[column].median())

    for column in CATEGORICAL_COLUMNS:
        if column in data.columns:
            data[column] = data[column].astype("category")

    capping_summary: dict[str, dict[str, float | int]] = {}
    capped_values = 0
    for column in outlier_columns:
        if column not in data.columns:
            continue

        lower = data[column].quantile(0.25)
        upper = data[column].quantile(0.75)
        iqr = upper - lower
        lower_bound = lower - 1.5 * iqr
        upper_bound = upper + 1.5 * iqr
        if lower_bound >= upper_bound:
            continue
        lower_bound = max(0.0, lower_bound)

        below = int((data[column] < lower_bound).sum())
        above = int((data[column] > upper_bound).sum())
        capped_values += below + above
        data[column] = data[column].clip(lower=lower_bound, upper=upper_bound)
        capping_summary[column] = {
            "lower_bound": float(lower_bound),
            "upper_bound": float(upper_bound),
            "values_capped": below + above,
        }

    missing_after = int(data.isna().sum().sum())
    summary: dict[str, object] = {
        "input_rows": int(df.shape[0]),
        "output_rows": int(data.shape[0]),
        "duplicate_rows_removed": duplicate_count,
        "missing_values_before": missing_before,
        "missing_values_after": missing_after,
        "outlier_columns_checked": len(capping_summary),
        "outlier_values_capped": capped_values,
        "capping_bounds": capping_summary,
    }
    return data, summary


def preprocess_file(input_path: Path, output_path: Path) -> dict[str, object]:
    """Read, clean, validate, and save an Ames Housing CSV file."""
    if not input_path.is_file():
        raise FileNotFoundError(f"Input dataset not found: {input_path}")

    raw = pd.read_csv(input_path)
    cleaned, summary = clean_data(raw)

    if cleaned.isna().sum().sum() != 0:
        raise ValueError("Cleaning left missing values in the output dataset")

    if cleaned.duplicated().sum() != 0:
        raise ValueError("Cleaning left duplicate rows in the output dataset")

    if "SalePrice" not in cleaned.columns:
        raise ValueError("Required target column 'SalePrice' is missing")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(output_path, index=False)
    return summary


def parse_args() -> argparse.Namespace:
    project_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Clean the Ames Housing dataset")
    parser.add_argument(
        "--input",
        type=Path,
        default=project_root / "data" / "raw" / "AmesHousing.csv",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=project_root / "data" / "cleaned" / "AmesHousing_cleaned.csv",
    )
    return parser.parse_args()


if __name__ == "__main__":
    arguments = parse_args()
    result = preprocess_file(arguments.input, arguments.output)
    print(json.dumps(result, indent=2))
