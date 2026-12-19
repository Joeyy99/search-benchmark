# Algorithms and Interfaces

## Agreed interfaces

These signatures are a contract between the students. Do not change them
without agreeing with the repository owner.

```python
sequential_search(data: Sequence[int], target: int) -> SearchResult
binary_search(sorted_data: Sequence[int], target: int) -> SearchResult
sort_dataset(values: Sequence[int]) -> list[int]
```

`SearchResult` (in `algorithms/search_result.py`) has these fields:
`algorithm_name`, `target`, `found`, `index`, `comparisons`.

## Comparison counting convention

To make the comparison fair, both algorithms count the same way:

> **One comparison = one element of the list that is examined against the target.**

- **Sequential search:** each element visited counts as 1. Finding the target
  at position `i` (0-based) costs `i + 1`. An unsuccessful search costs `n`.
- **Binary search:** each middle element examined counts as 1, even if the
  code checks "equal", "less" and "greater" for that same element.
- Sorting comparisons are NOT included in the search comparison count.
  See `benchmark-methodology.md` for how sorting cost is reported.

## Sequential search

Checks elements from the first to the last until the target is found. Works on
unsorted data. Returns the first occurrence.

## Sorting

Returns a new ascending list and never modifies the original, because
sequential search uses the original order. The sorting algorithm is chosen by
its owner and documented in this file.

## Binary search

Requires sorted data. Examines the middle element and discards half of the
range each step. For 10 elements at most 4 comparisons are needed. With
repeated values any matching position is valid.
