# Project Overview

## Goal

Compare **sequential search** and **binary search** on the same datasets and
the same search targets, using two metrics: number of comparisons and execution
time.

## Assignment stages

| # | Stage | Where it lives |
|---|-------|----------------|
| 1 | Generate datasets | `datasets/generator.py`, `data/datasets/sample_datasets.json` |
| 2 | Select search targets | `Dataset.successful_targets` / `Dataset.unsuccessful_targets` |
| 3 | Execute sequential search | `algorithms/sequential_search.py` |
| 4 | Sort datasets | `algorithms/sorting.py` |
| 5 | Execute binary search | `algorithms/binary_search.py` |
| 6 | Count comparisons | `SearchResult.comparisons` |
| 7 | Measure execution times | `benchmark/runner.py`, `SearchMetrics.elapsed_ns` |
| 8 | Interpret and compare results | `reporting/results_table.py`, final conclusions |

## Hard rule

Every dataset contains exactly **10 elements**. It is enforced by
`validate_datasets` and tested in `tests/test_datasets.py`.

## Architecture

```text
datasets (load + validate) -> runner -> algorithms -> SearchResult
                                  |
                                  v
                           SearchMetrics -> results table
```

- `SearchResult` is the common return type of both search algorithms.
- `SearchMetrics` adds the dataset identifier and the measured time.
- The runner is the only module that knows about both algorithms.

## Current status

Boilerplate only. Unimplemented functions raise `NotImplementedError`, and the
matching behavior tests are skipped with an explicit message.
