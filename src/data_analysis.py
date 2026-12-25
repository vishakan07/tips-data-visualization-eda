"""
Data loading and exploratory data analysis utilities for the Tips dataset project.
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd
import seaborn as sns


REQUIRED_COLUMNS = ["total_bill", "tip", "sex", "smoker", "day", "time", "size"]
NUMERIC_COLUMNS = ["total_bill", "tip", "size"]
CATEGORICAL_COLUMNS = ["sex", "smoker", "day", "time"]


def load_tips_dataset() -> pd.DataFrame:
    """Load the built-in Seaborn tips dataset and validate expected columns."""
    df = sns.load_dataset("tips")
    validate_dataset(df)
    return df.copy()


def validate_dataset(df: pd.DataFrame, required_columns: Iterable[str] = REQUIRED_COLUMNS) -> None:
    """Validate that the dataset is non-empty and contains required columns."""
    if df is None or df.empty:
        raise ValueError("Dataset is empty. Unable to perform analysis.")

    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {missing_columns}")


def get_dataset_overview(df: pd.DataFrame) -> dict:
    """Return key structural information about the dataset."""
    validate_dataset(df)
    rows, cols = df.shape
    return {
        "rows": int(rows),
        "columns": int(cols),
        "column_names": list(df.columns),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "missing_values": df.isna().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
        "numeric_columns": [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])],
        "categorical_columns": [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c])],
    }


def get_statistical_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Return descriptive statistics for numeric columns."""
    validate_dataset(df)
    return df[NUMERIC_COLUMNS].describe().T


def get_average_tip_by_day(df: pd.DataFrame) -> pd.DataFrame:
    """Compute average tip per day, ordered by weekday sequence when possible."""
    validate_dataset(df)
    day_order = ["Thur", "Fri", "Sat", "Sun"]
    grouped = (
        df.groupby("day", observed=True)["tip"]
        .mean()
        .reindex(day_order)
        .dropna()
        .reset_index()
    )
    grouped.columns = ["day", "average_tip"]
    return grouped


def get_average_bill_by_time(df: pd.DataFrame) -> pd.DataFrame:
    """Compute average total bill by meal time."""
    validate_dataset(df)
    grouped = df.groupby("time", observed=True)["total_bill"].mean().reset_index()
    grouped.columns = ["time", "average_total_bill"]
    return grouped


def get_correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Compute correlation matrix for numeric columns."""
    validate_dataset(df)
    return df[NUMERIC_COLUMNS].corr()


def get_strongest_correlation(corr_matrix: pd.DataFrame) -> dict:
    """Identify the strongest absolute correlation excluding self-correlations."""
    if corr_matrix.empty:
        raise ValueError("Correlation matrix is empty.")

    best = {"feature_a": None, "feature_b": None, "correlation": 0.0}
    cols = list(corr_matrix.columns)
    for i, col_a in enumerate(cols):
        for col_b in cols[i + 1 :]:
            value = float(corr_matrix.loc[col_a, col_b])
            if abs(value) > abs(best["correlation"]):
                best = {"feature_a": col_a, "feature_b": col_b, "correlation": value}
    return best


def summarize_key_findings(df: pd.DataFrame) -> dict:
    """Compute key numeric findings used in report text and chart annotations."""
    validate_dataset(df)
    corr = get_correlation_matrix(df)
    strongest = get_strongest_correlation(corr)
    avg_tip_day = get_average_tip_by_day(df)
    avg_bill_time = get_average_bill_by_time(df)
    tip_by_day = df.groupby("day", observed=True)["tip"].median().reindex(["Thur", "Fri", "Sat", "Sun"]).dropna()

    highest_tip_day = avg_tip_day.loc[avg_tip_day["average_tip"].idxmax()]
    lowest_tip_day = avg_tip_day.loc[avg_tip_day["average_tip"].idxmin()]
    busiest_tip_median_day = tip_by_day.idxmax()

    dinner = avg_bill_time.loc[avg_bill_time["time"] == "Dinner", "average_total_bill"]
    lunch = avg_bill_time.loc[avg_bill_time["time"] == "Lunch", "average_total_bill"]
    dinner_avg = float(dinner.iloc[0]) if not dinner.empty else float("nan")
    lunch_avg = float(lunch.iloc[0]) if not lunch.empty else float("nan")

    return {
        "row_count": int(df.shape[0]),
        "column_count": int(df.shape[1]),
        "total_bill_mean": float(df["total_bill"].mean()),
        "total_bill_median": float(df["total_bill"].median()),
        "tip_mean": float(df["tip"].mean()),
        "tip_median": float(df["tip"].median()),
        "highest_avg_tip_day": str(highest_tip_day["day"]),
        "highest_avg_tip_value": float(highest_tip_day["average_tip"]),
        "lowest_avg_tip_day": str(lowest_tip_day["day"]),
        "lowest_avg_tip_value": float(lowest_tip_day["average_tip"]),
        "highest_median_tip_day": str(busiest_tip_median_day),
        "dinner_avg_total_bill": dinner_avg,
        "lunch_avg_total_bill": lunch_avg,
        "strongest_correlation": strongest,
        "correlation_total_bill_tip": float(corr.loc["total_bill", "tip"]),
    }


def format_currency(value: float) -> str:
    """Format a numeric value as USD-style currency for labels."""
    return f"${value:,.2f}"


def ensure_output_dir(path: str | Path) -> Path:
    """Create an output directory if it does not exist and return its Path."""
    output_path = Path(path)
    output_path.mkdir(parents=True, exist_ok=True)
    return output_path
