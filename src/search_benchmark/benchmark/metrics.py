"""Metrics recorded for every search execution."""

from dataclasses import dataclass
from typing import Optional

from search_benchmark.algorithms.search_result import SearchResult


@dataclass(frozen=True)
class SearchMetrics:
    """One row of benchmark evidence: one algorithm, one dataset, one target.

    Attributes:
        algorithm_name: Algorithm that was executed.
        dataset_id: Identifier of the dataset used.
        target: Value that was searched.
        found: Whether the target was found.
        index: Position where it was found, or ``None``.
        comparisons: Number of comparisons performed.
        elapsed_ns: Execution time in nanoseconds (``time.perf_counter_ns``).
    """

    algorithm_name: str
    dataset_id: str
    target: int
    found: bool
    index: Optional[int]
    comparisons: int
    elapsed_ns: int

    @classmethod
    def from_search_result(
        cls, dataset_id: str, result: SearchResult, elapsed_ns: int
    ) -> "SearchMetrics":
        """Combine a ``SearchResult`` with its dataset and measured time."""
        return cls(
            algorithm_name=result.algorithm_name,
            dataset_id=dataset_id,
            target=result.target,
            found=result.found,
            index=result.index,
            comparisons=result.comparisons,
            elapsed_ns=elapsed_ns,
        )
