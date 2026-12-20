# Search Benchmark

Laboratory 09 of the Algorithms course. This project compares **sequential
search** and **binary search** by running both algorithms on the same datasets
and the same search targets, counting comparisons and measuring execution time.

> **Status: boilerplate.** The project structure, the dataset loader, the
> dataset validation and the interfaces are ready. The search algorithms,
> sorting, benchmark runner and results table are intentionally **not
> implemented yet**. Each one raises `NotImplementedError` until its owner
> implements it.

## Assignment stages

1. Generate datasets.
2. Select search targets.
3. Execute sequential search.
4. Sort datasets.
5. Execute binary search.
6. Count comparisons.
7. Measure execution times.
8. Interpret and compare results.

**Mandatory rule:** every dataset contains exactly **10 elements**.

## Requirements

- Python 3.9 or newer
- No external dependencies (standard library only)

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the tests

```powershell
python -m unittest discover -s tests -v
```

Tests for features that are not implemented yet are reported as `skipped`
with a message naming the student who must implement them.

## Run the program

```powershell
python -m search_benchmark.main
```

## Project layout

```text
data/datasets/sample_datasets.json   Deterministic sample datasets (10 values each)
docs/                                Project documentation
src/search_benchmark/algorithms/     Sequential search, binary search, sorting
src/search_benchmark/datasets/       Dataset model, loader, validation, generator
src/search_benchmark/benchmark/      Metrics and benchmark runner
src/search_benchmark/reporting/      Results table
tests/                               unittest test suite
```

## Team

| Student | Responsibility |
|---------|----------------|
| Joel    | Architecture, boilerplate, sorting, integration, final validation |
| David   | Sequential search and results table |
| Derlis  | Binary search and search agreement tests |
| Juan    | Benchmark runner, time measurements and conclusions |

See [CONTRIBUTING.md](CONTRIBUTING.md) for the Git workflow and
[docs/](docs/) for the technical documentation.
