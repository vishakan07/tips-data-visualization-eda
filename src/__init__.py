"""Convenience exports for project modules."""

from .data_analysis import (
    load_tips_dataset,
    validate_dataset,
    get_dataset_overview,
    get_statistical_summary,
    get_correlation_matrix,
    get_strongest_correlation,
    summarize_key_findings,
)
from .visualization import generate_all_visualizations, create_dashboard

__all__ = [
    "load_tips_dataset",
    "validate_dataset",
    "get_dataset_overview",
    "get_statistical_summary",
    "get_correlation_matrix",
    "get_strongest_correlation",
    "summarize_key_findings",
    "generate_all_visualizations",
    "create_dashboard",
]
