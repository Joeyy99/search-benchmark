"""Binary search.

Owner: Derlis.
"""

from typing import Sequence

from search_benchmark.algorithms.search_result import SearchResult

ALGORITHM_NAME = "binary_search"


def binary_search(sorted_data: Sequence[int], target: int) -> SearchResult:
    """Search ``target`` in ``sorted_data`` by repeatedly halving the range.

    Precondition: ``sorted_data`` is sorted in ascending order. Use
    ``sort_dataset`` from ``search_benchmark.algorithms.sorting`` first.
    The input must not be modified.

    Args:
        sorted_data: Values sorted in ascending order.
        target: Value to look for.

    Returns:
        A ``SearchResult`` with ``algorithm_name`` equal to ``ALGORITHM_NAME``.
        ``index`` is a position in ``sorted_data`` where ``target`` appears
        (with repeated values, any matching position is valid), or ``None``.
        ``comparisons`` follows the convention in docs/algorithms.md.
    """
    raise NotImplementedError("binary_search is pending: Derlis must implement it.")
