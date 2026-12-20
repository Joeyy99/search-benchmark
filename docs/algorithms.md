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

`sort_dataset` returns a new ascending list and never modifies the original,
because sequential search uses the original order of the same dataset.

The chosen algorithm is **insertion sort**. It builds the sorted list one
element at a time: each element is compared with the elements to its left,
the greater ones are shifted one position to the right, and the element is
inserted in the gap. It uses `>` (not `>=`), so repeated values keep their
relative order. For 10 elements the cost is negligible: at most 45
comparisons (reverse-sorted input) and at least 9 (already sorted input).
Sorting comparisons are not part of the search comparison count.

## Binary search

Requires sorted data. Examines the middle element and discards half of the
range each step. For 10 elements at most 4 comparisons are needed. With
repeated values any matching position is valid.
