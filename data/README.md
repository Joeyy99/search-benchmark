# Data

`datasets/sample_datasets.json` contains the deterministic sample datasets used
for development, tests and the benchmark.

## Format

```json
{
  "datasets": [
    {
      "id": "unique_identifier",
      "scenario": "unsorted | sorted | reverse_sorted | repeated_values",
      "description": "Human-readable description.",
      "values": [10 integers],
      "successful_targets": [integers that exist in values],
      "unsuccessful_targets": [integers that do NOT exist in values]
    }
  ]
}
```

## Rules

- Every dataset has exactly 10 integers.
- Identifiers are unique.
- Successful targets exist in `values`; unsuccessful targets do not.
- Both search algorithms use the same targets for the same dataset.
- The file is checked by `validate_datasets` and by `tests/test_datasets.py`.
