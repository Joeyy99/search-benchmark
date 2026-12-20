"""Sorting support for binary search.

Owner: Joel.
"""

from typing import Sequence


def sort_dataset(values: Sequence[int]) -> list[int]:
    """Return a NEW list with ``values`` sorted in ascending order.

    The input must not be modified, because sequential search uses the
    original order of the same dataset. Repeated values must be preserved.

    The algorithm used is insertion sort: it builds the sorted list one
    element at a time, inserting each element in its correct position.

    Args:
        values: Values to sort.

    Returns:
        A new ascending list containing the same elements.
    """
    # Work on a copy so the original dataset is never modified.
    sorted_values = list(values)

    for current_index in range(1, len(sorted_values)):
        current_value = sorted_values[current_index]
        previous_index = current_index - 1

        # Shift every greater element one position to the right.
        while previous_index >= 0 and sorted_values[previous_index] > current_value:
            sorted_values[previous_index + 1] = sorted_values[previous_index]
            previous_index -= 1

        # Insert the current value into the gap that was left.
        sorted_values[previous_index + 1] = current_value

    return sorted_values