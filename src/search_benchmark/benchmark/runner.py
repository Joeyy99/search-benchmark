"""Benchmark execution architecture.

Owner: Juan.

Plan for the full benchmark (see docs/benchmark-methodology.md):

1. For each dataset, run ``sequential_search`` on the ORIGINAL values.
2. Sort the dataset with ``sort_dataset``.
3. Run ``binary_search`` on the SORTED values.
4. Use the SAME targets (``Dataset.all_targets``) for both algorithms.
5. Collect one ``SearchMetrics`` per algorithm, dataset and target.
"""

from typing import Callable, Sequence

from search_benchmark.algorithms.search_result import SearchResult
from search_benchmark.benchmark.metrics import SearchMetrics
from search_benchmark.datasets.models import Dataset

# Signature shared by sequential_search and binary_search.
SearchFunction = Callable[[Sequence[int], int], SearchResult]


def measure_search(
    search_function: SearchFunction,
    data: Sequence[int],
    target: int,
    dataset_id: str,
) -> SearchMetrics:
    """Run one search and return its result together with the elapsed time.

    Args:
        search_function: ``sequential_search`` or ``binary_search``.
        data: Data passed to the algorithm (sorted data for binary search).
        target: Value to search.
        dataset_id: Identifier stored in the returned metrics.

    Returns:
        A ``SearchMetrics`` with comparisons and ``elapsed_ns`` filled in.
    """
    raise NotImplementedError("measure_search is pending: Juan must implement it.")


def run_benchmark(datasets: Sequence[Dataset]) -> list[SearchMetrics]:
    """Run both algorithms on every dataset and target.

    Args:
        datasets: Validated datasets (exactly 10 elements each).

    Returns:
        All collected metrics, for both algorithms.
    """
    raise NotImplementedError("run_benchmark is pending: Juan must implement it.")
