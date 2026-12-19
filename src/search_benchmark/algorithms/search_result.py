"""Shared result structure returned by every search algorithm.

Both ``sequential_search`` and ``binary_search`` MUST return a ``SearchResult``.
Using one common structure keeps the benchmark code independent from the
algorithm that produced the result.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class SearchResult:
    """Outcome of one search.

    Attributes:
        algorithm_name: Name of the algorithm, e.g. ``"sequential_search"``.
        target: The value that was searched.
        found: ``True`` if the target exists in the data.
        index: Position of the target in the searched list, or ``None`` when
            the target was not found. For sequential search it is the first
            occurrence. For binary search it is the position in the SORTED list.
        comparisons: Number of comparisons between the target and list
            elements. See docs/algorithms.md for the counting convention.
    """

    algorithm_name: str
    target: int
    found: bool
    index: Optional[int]
    comparisons: int

    def __post_init__(self) -> None:
        if self.found and self.index is None:
            raise ValueError("A successful search must provide an index.")
        if not self.found and self.index is not None:
            raise ValueError("An unsuccessful search must have index None.")
        if self.comparisons < 0:
            raise ValueError("The number of comparisons cannot be negative.")
