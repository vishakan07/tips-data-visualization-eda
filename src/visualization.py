"""
Visualization utilities for the Tips dataset project.
All charts use a consistent, professional Seaborn/Matplotlib style.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from .data_analysis import (
    NUMERIC_COLUMNS,
    ensure_output_dir,
    format_currency,
    get_average_tip_by_day,
    get_correlation_matrix,
    get_strongest_correlation,
    summarize_key_findings,
    validate_dataset,
)


DEFAULT_PALETTE = "viridis"
DAY_PALETTE = "crest"
TIME_PALETTE = {"Lunch": "#4C72B0", "Dinner": "#DD8452"}


def set_visual_style() -> None:
    """Apply a consistent professional visual style."""
    sns.set_theme(style="whitegrid", context="notebook", palette=DEFAULT_PALETTE)
    plt.rcParams.update(
        {
            "figure.dpi": 120,
            "savefig.dpi": 150,
            "axes.titlesize": 13,
            "axes.labelsize": 11,
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "legend.fontsize": 10,
            "figure.titlesize": 15,
            "axes.titleweight": "bold",
        }
    )


def _finalize_plot(fig: plt.Figure, output_path: str | Path | None = None, show: bool = False) -> Path | None:
    """Apply layout, optionally save, show, and close a figure."""
    fig.tight_layout()
    saved_path = None
    if output_path:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_path, dpi=150, bbox_inches="tight")
        saved_path = output_path
    if show:
        plt.show()
    else:
        plt.close(fig)
    return saved_path


def plot_histogram(df: pd.DataFrame, output_path: str | Path | None = None, show: bool = False, ax: plt.Axes | None = None) -> dict:
    """Create a histogram of total bill distribution."""
    validate_dataset(df)
    set_visual_style()
    findings = summarize_key_findings(df)

    owns_fig = ax is None
    fig, ax = (plt.subplots(figsize=(8, 5)) if owns_fig else (ax.figure, ax))

    sns.histplot(
        data=df,
        x="total_bill",
        bins=15,
        kde=True,
        color="#2A9D8F",
        edgecolor="white",
        linewidth=0.7,
        ax=ax,
    )
    mean_val = findings["total_bill_mean"]
    median_val = findings["total_bill_median"]
    ax.axvline(mean_val, color="#E76F51", linestyle="--", linewidth=1.5, label=f"Mean: {format_currency(mean_val)}")
    ax.axvline(median_val, color="#264653", linestyle=":", linewidth=1.8, label=f"Median: {format_currency(median_val)}")
    ax.set_title("Most Total Bills Cluster Between $10 and $20")
    ax.set_xlabel("Total Bill (USD)")
    ax.set_ylabel("Number of Transactions")
    ax.legend(frameon=False)

    takeaway = (
        f"Total bills are right-skewed (median {format_currency(median_val)}, mean {format_currency(mean_val)}), "
        "with most checks in the $10-$20 range and fewer high-value outliers."
    )

    saved = _finalize_plot(fig, output_path, show) if owns_fig else None
    return {"takeaway": takeaway, "path": str(saved) if saved else None, "figure": fig}


def plot_bar_chart(df: pd.DataFrame, output_path: str | Path | None = None, show: bool = False, ax: plt.Axes | None = None) -> dict:
    """Create a bar chart comparing average tips by day."""
    validate_dataset(df)
    set_visual_style()
    avg_tip_day = get_average_tip_by_day(df)

    owns_fig = ax is None
    fig, ax = (plt.subplots(figsize=(8, 5)) if owns_fig else (ax.figure, ax))

    sns.barplot(
        data=avg_tip_day,
        x="day",
        y="average_tip",
        hue="day",
        palette=DAY_PALETTE,
        legend=False,
        ax=ax,
    )
    ax.set_title("Average Tip Is Highest on Sunday")
    ax.set_xlabel("Day of Week")
    ax.set_ylabel("Average Tip (USD)")

    for container in ax.containers:
        ax.bar_label(container, fmt="$%.2f", padding=3, fontsize=9)

    max_row = avg_tip_day.loc[avg_tip_day["average_tip"].idxmax()]
    min_row = avg_tip_day.loc[avg_tip_day["average_tip"].idxmin()]
    takeaway = (
        f"Sunday has the highest average tip ({format_currency(max_row['average_tip'])}), which is "
        f"{format_currency(max_row['average_tip'] - min_row['average_tip'])} higher than "
        f"{min_row['day']} ({format_currency(min_row['average_tip'])}), the lowest day."
    )

    saved = _finalize_plot(fig, output_path, show) if owns_fig else None
    return {"takeaway": takeaway, "path": str(saved) if saved else None, "figure": fig}


def plot_box_plot(df: pd.DataFrame, output_path: str | Path | None = None, show: bool = False, ax: plt.Axes | None = None) -> dict:
    """Create a box plot of tip distribution by day."""
    validate_dataset(df)
    set_visual_style()

    owns_fig = ax is None
    fig, ax = (plt.subplots(figsize=(8, 5)) if owns_fig else (ax.figure, ax))

    day_order = ["Thur", "Fri", "Sat", "Sun"]
    sns.boxplot(
        data=df,
        x="day",
        y="tip",
        order=day_order,
        hue="day",
        palette="Set2",
        legend=False,
        linewidth=1.1,
        fliersize=3,
        ax=ax,
    )
    ax.set_title("Tip Amounts Vary Most on Weekend Days")
    ax.set_xlabel("Day of Week")
    ax.set_ylabel("Tip Amount (USD)")

    medians = df.groupby("day", observed=True)["tip"].median().reindex(day_order).dropna()
    max_day = medians.idxmax()
    min_day = medians.idxmin()
    takeaway = (
        f"Tip medians range from {format_currency(medians.min())} ({min_day}) to {format_currency(medians.max())} ({max_day}), "
        "with weekend boxes showing wider spread and more high-tip outliers."
    )

    saved = _finalize_plot(fig, output_path, show) if owns_fig else None
    return {"takeaway": takeaway, "path": str(saved) if saved else None, "figure": fig}


def plot_scatter_plot(df: pd.DataFrame, output_path: str | Path | None = None, show: bool = False, ax: plt.Axes | None = None) -> dict:
    """Create a scatter plot comparing total bill and tip, colored by time."""
    validate_dataset(df)
    set_visual_style()
    corr = df["total_bill"].corr(df["tip"])

    owns_fig = ax is None
    fig, ax = (plt.subplots(figsize=(8, 5)) if owns_fig else (ax.figure, ax))

    sns.scatterplot(
        data=df,
        x="total_bill",
        y="tip",
        hue="time",
        style="time",
        palette=TIME_PALETTE,
        s=70,
        alpha=0.85,
        edgecolor="white",
        linewidth=0.4,
        ax=ax,
    )
    sns.regplot(
        data=df,
        x="total_bill",
        y="tip",
        scatter=False,
        color="#6C757D",
        line_kws={"linewidth": 1.5, "linestyle": "--", "alpha": 0.8},
        ax=ax,
    )
    ax.set_title("Higher Bills Generally Correspond to Higher Tips")
    ax.set_xlabel("Total Bill (USD)")
    ax.set_ylabel("Tip Amount (USD)")
    ax.legend(title="Meal Time", frameon=False)

    takeaway = (
        f"Total bill and tip show a positive relationship (r = {corr:.2f}); dinner bills appear more often at higher values, "
        "but the association does not prove bill size alone causes tip amount."
    )

    saved = _finalize_plot(fig, output_path, show) if owns_fig else None
    return {"takeaway": takeaway, "path": str(saved) if saved else None, "figure": fig}


def plot_correlation_heatmap(df: pd.DataFrame, output_path: str | Path | None = None, show: bool = False, ax: plt.Axes | None = None) -> dict:
    """Create a correlation heatmap for numeric columns."""
    validate_dataset(df)
    set_visual_style()
    corr = get_correlation_matrix(df)
    strongest = get_strongest_correlation(corr)

    owns_fig = ax is None
    fig, ax = (plt.subplots(figsize=(7, 5)) if owns_fig else (ax.figure, ax))

    mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="YlGnBu",
        vmin=-1,
        vmax=1,
        center=0,
        square=True,
        linewidths=0.5,
        linecolor="white",
        cbar_kws={"shrink": 0.8, "label": "Correlation Coefficient"},
        ax=ax,
        mask=mask,
    )
    ax.set_title("Total Bill and Tip Show the Strongest Positive Correlation")
    ax.set_xlabel("Numeric Features")
    ax.set_ylabel("Numeric Features")

    takeaway = (
        f"Strongest correlation: {strongest['feature_a']} vs {strongest['feature_b']} (r = {strongest['correlation']:.2f}); "
        "party size also relates positively to bill and tip, but correlations indicate association, not causation."
    )

    saved = _finalize_plot(fig, output_path, show) if owns_fig else None
    return {"takeaway": takeaway, "path": str(saved) if saved else None, "figure": fig, "correlation_matrix": corr}


def create_dashboard(df: pd.DataFrame, output_path: str | Path, show: bool = False) -> dict:
    """Create a 2x2 dashboard with histogram, box plot, scatter plot, and heatmap."""
    validate_dataset(df)
    set_visual_style()

    fig, axes = plt.subplots(2, 2, figsize=(14, 10), dpi=150)
    fig.suptitle("Tips Dataset Overview Dashboard", fontsize=16, fontweight="bold", y=0.98)

    hist = plot_histogram(df, ax=axes[0, 0])
    box = plot_box_plot(df, ax=axes[0, 1])
    scatter = plot_scatter_plot(df, ax=axes[1, 0])
    heat = plot_correlation_heatmap(df, ax=axes[1, 1])

    # Improve spacing for dashboard readability
    for ax in axes.flat:
        ax.title.set_fontsize(11)

    fig.tight_layout(rect=[0, 0, 1, 0.96])
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=150, bbox_inches="tight")
    if show:
        plt.show()
    else:
        plt.close(fig)

    return {
        "path": str(output_path),
        "takeaways": {
            "histogram": hist["takeaway"],
            "box_plot": box["takeaway"],
            "scatter_plot": scatter["takeaway"],
            "correlation_heatmap": heat["takeaway"],
        },
    }


def generate_all_visualizations(df: pd.DataFrame, output_dir: str | Path, show: bool = False) -> dict:
    """Generate and save all required charts and the combined dashboard."""
    validate_dataset(df)
    out = ensure_output_dir(output_dir)

    results = {
        "histogram": plot_histogram(df, out / "histogram.png", show=show),
        "bar_chart": plot_bar_chart(df, out / "bar_chart.png", show=show),
        "box_plot": plot_box_plot(df, out / "box_plot.png", show=show),
        "scatter_plot": plot_scatter_plot(df, out / "scatter_plot.png", show=show),
        "correlation_heatmap": plot_correlation_heatmap(df, out / "correlation_heatmap.png", show=show),
    }
    dashboard = create_dashboard(df, out / "tips_overview.png", show=show)
    results["dashboard"] = dashboard
    return results
