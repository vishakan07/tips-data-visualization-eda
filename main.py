"""
Main entry point for the Data Visualization Project.

Runs exploratory data analysis on the Seaborn tips dataset, generates all
required charts, saves the dashboard, and prints a concise findings report.
"""

from __future__ import annotations

from pathlib import Path

from src.data_analysis import (
    format_currency,
    get_average_tip_by_day,
    get_correlation_matrix,
    get_dataset_overview,
    get_statistical_summary,
    get_strongest_correlation,
    load_tips_dataset,
    summarize_key_findings,
)
from src.visualization import generate_all_visualizations


PROJECT_ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_ROOT / "outputs"


def print_section(title: str) -> None:
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)


def run_eda_report(df) -> dict:
    """Print a structured EDA report and return key findings."""
    overview = get_dataset_overview(df)
    summary = get_statistical_summary(df)
    corr = get_correlation_matrix(df)
    strongest = get_strongest_correlation(corr)
    findings = summarize_key_findings(df)

    print_section("PROJECT: Data Visualization and Exploratory Data Analysis Using Python")
    print("Dataset: Seaborn 'tips' (restaurant tipping data)")

    print_section("1) DATASET LOADING & INSPECTION")
    print(f"Rows: {overview['rows']}")
    print(f"Columns: {overview['columns']}")
    print(f"Column names: {overview['column_names']}")

    print("\nFirst 5 records:")
    print(df.head().to_string(index=False))
    print("\nLast 5 records:")
    print(df.tail().to_string(index=False))

    print("\nColumn info (data types and non-null counts):")
    print(df.info())

    print("\nData types:")
    for col, dtype in overview["dtypes"].items():
        print(f"  - {col}: {dtype}")

    print_section("2) DATA QUALITY CHECKS")
    print("Missing values per column:")
    for col, missing in overview["missing_values"].items():
        print(f"  - {col}: {missing}")
    print(f"Total missing values: {sum(overview['missing_values'].values())}")
    print(f"Duplicate rows: {overview['duplicate_rows']}")
    if sum(overview["missing_values"].values()) == 0 and overview["duplicate_rows"] == 0:
        print("Result: No missing values or duplicate rows detected. The dataset is clean for this analysis.")

    print_section("3) STATISTICAL SUMMARY (NUMERICAL COLUMNS)")
    print(summary.round(3).to_string())
    print("\nInterpretation:")
    print(
        f"- Total bill ranges from {format_currency(df['total_bill'].min())} to {format_currency(df['total_bill'].max())} "
        f"with a mean of {format_currency(findings['total_bill_mean'])} (median {format_currency(findings['total_bill_median'])})."
    )
    print(
        f"- Tips range from {format_currency(df['tip'].min())} to {format_currency(df['tip'].max())} "
        f"with a mean of {format_currency(findings['tip_mean'])} (median {format_currency(findings['tip_median'])})."
    )
    print(
        f"- Party size ranges from {int(df['size'].min())} to {int(df['size'].max())} (mean {df['size'].mean():.2f}), "
        "indicating mostly small dining groups."
    )

    print_section("4) COLUMN TYPE IDENTIFICATION")
    print(f"Numerical columns: {overview['numeric_columns']}")
    print(f"Categorical columns: {overview['categorical_columns']}")

    print_section("5) GROUP-WISE ANALYSIS")
    avg_tip_day = get_average_tip_by_day(df)
    print("Average tip by day:")
    print(avg_tip_day.to_string(index=False))
    avg_bill_time = df.groupby("time", observed=True)["total_bill"].mean().round(3)
    print("\nAverage total bill by time:")
    for idx, val in avg_bill_time.items():
        print(f"  - {idx}: {format_currency(float(val))}")
    avg_tip_smoker = df.groupby("smoker", observed=True)["tip"].mean().round(3)
    print("\nAverage tip by smoker status:")
    for idx, val in avg_tip_smoker.items():
        print(f"  - {idx}: {format_currency(float(val))}")

    print("\nInterpretation:")
    print(
        f"- {findings['highest_avg_tip_day']} shows the highest average tip ({format_currency(findings['highest_avg_tip_value'])}); "
        f"{findings['lowest_avg_tip_day']} shows the lowest ({format_currency(findings['lowest_avg_tip_value'])})."
    )
    print(
        f"- Dinner bills average {format_currency(findings['dinner_avg_total_bill'])} vs lunch {format_currency(findings['lunch_avg_total_bill'])}, "
        "suggesting higher spending at dinner in this sample."
    )

    print_section("6) CORRELATION ANALYSIS (NUMERICAL)")
    print(corr.round(3).to_string())
    print(
        f"\nStrongest correlation: {strongest['feature_a']} vs {strongest['feature_b']} "
        f"(r = {strongest['correlation']:.3f})."
    )
    print("Note: Correlation measures association, not causation.")

    return findings


def main() -> None:
    """Execute the full analysis and visualization pipeline."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df = load_tips_dataset()
    findings = run_eda_report(df)

    print_section("7) GENERATING VISUALIZATIONS")
    results = generate_all_visualizations(df, OUTPUT_DIR, show=False)

    chart_keys = ["histogram", "bar_chart", "box_plot", "scatter_plot", "correlation_heatmap"]
    for key in chart_keys:
        path = results[key]["path"]
        print(f"- Saved {key}: {path}")
        print(f"  Takeaway: {results[key]['takeaway']}")

    print(f"- Saved dashboard: {results['dashboard']['path']}")

    print_section("8) FINAL CONCLUSION")
    print(
        f"- The dataset contains {findings['row_count']} restaurant transactions with no missing or duplicate records."
    )
    print(
        f"- Total bills are right-skewed (mean {format_currency(findings['total_bill_mean'])}, median {format_currency(findings['total_bill_median'])}), "
        "meaning most bills are moderate with a few high-value checks."
    )
    print(
        f"- Average tips peak on {findings['highest_avg_tip_day']} ({format_currency(findings['highest_avg_tip_value'])}), "
        f"and tip variability is larger on weekend days."
    )
    print(
        f"- Total bill and tip have the strongest positive correlation (r = {findings['correlation_total_bill_tip']:.2f}); "
        "higher bills tend to come with higher tips, but this is an association, not proof of causation."
    )
    print("- Practical lesson: Use charts matched to the question (distribution, comparison, spread, relationship, correlation).")

    print_section("EXECUTION COMPLETE")
    print(f"All outputs saved in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
