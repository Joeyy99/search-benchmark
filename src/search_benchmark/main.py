"""Entry point: python -m search_benchmark.main"""

from search_benchmark.benchmark.runner import run_benchmark
from search_benchmark.datasets.loader import DatasetValidationError, load_datasets
from search_benchmark.reporting.results_table import build_results_table


def main() -> int:
    """Load the datasets and run the benchmark when it is available."""
    try:
        datasets = load_datasets()
    except DatasetValidationError as error:
        print(f"Invalid datasets: {error}")
        return 1

    print(f"Loaded {len(datasets)} valid datasets (10 elements each):")
    for dataset in datasets:
        print(f"  - {dataset.dataset_id} [{dataset.scenario}]: {list(dataset.values)}")

    try:
        metrics = run_benchmark(datasets)
    except NotImplementedError as error:
        print(f"Benchmark not available yet: {error}")
        return 0

    print(build_results_table(metrics))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
