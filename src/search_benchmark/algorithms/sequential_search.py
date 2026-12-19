"""Sequential (linear) search.

Owner: David.
"""

from typing import Sequence

from search_benchmark.algorithms.search_result import SearchResult

ALGORITHM_NAME = "sequential_search"


def sequential_search(data: Sequence[int], target: int) -> SearchResult:
    """Search ``target`` in ``data`` by checking elements one by one.

    The data does NOT need to be sorted. The input must not be modified.

    Args:
        data: Values to search, in their original order.
        target: Value to look for.

    Returns:
        A ``SearchResult`` with ``algorithm_name`` equal to ``ALGORITHM_NAME``.
        ``index`` is the FIRST position where ``target`` appears, or ``None``.
        ``comparisons`` follows the convention in docs/algorithms.md.
    """
    raise NotImplementedError("sequential_search is pending: David must implement it.")
