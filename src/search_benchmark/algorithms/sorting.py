"""Sorting support for binary search.

Owner: Derlis.
"""

from typing import Sequence


def sort_dataset(values: Sequence[int]) -> list[int]:
    """Return a NEW list with ``values`` sorted in ascending order.

    The input must not be modified, because sequential search uses the
    original order of the same dataset. Repeated values must be preserved.

    Args:
        values: Values to sort.

    Returns:
        A new ascending list containing the same elements.
    """
    raise NotImplementedError("sort_dataset is pending: Derlis must implement it.")
