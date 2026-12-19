"""Comparative results table.

Owner: Juan.
"""

from typing import Sequence

from search_benchmark.benchmark.metrics import SearchMetrics

TABLE_COLUMNS = (
    "Dataset",
    "Target",
    "Algorithm",
    "Found",
    "Comparisons",
    "Time (ns)",
)


def build_results_table(metrics: Sequence[SearchMetrics]) -> str:
    """Build a text table that compares both algorithms.

    Args:
        metrics: Metrics collected by the benchmark runner.

    Returns:
        A printable table using ``TABLE_COLUMNS`` as header.
    """
    raise NotImplementedError("build_results_table is pending: Juan must implement it.")
