"""Deterministic dataset generator.

The same seed always produces the same dataset, so every student can reproduce
the same experiments.
"""

import random

from search_benchmark.datasets.models import EXPECTED_DATASET_SIZE, Dataset

DEFAULT_MIN_VALUE = 1
DEFAULT_MAX_VALUE = 100
TARGETS_PER_KIND = 3


def generate_dataset(
    dataset_id: str,
    seed: int,
    min_value: int = DEFAULT_MIN_VALUE,
    max_value: int = DEFAULT_MAX_VALUE,
    allow_duplicates: bool = False,
) -> Dataset:
    """Generate a reproducible dataset with exactly 10 integers.

    Args:
        dataset_id: Identifier for the new dataset.
        seed: Seed for the random generator (same seed -> same dataset).
        min_value: Smallest possible value (inclusive).
        max_value: Largest possible value (inclusive).
        allow_duplicates: If ``False`` all values are different.

    Returns:
        A ``Dataset`` in random order with successful and unsuccessful targets.

    Raises:
        ValueError: If the value range is too small to build the dataset.
    """
    value_range = max_value - min_value + 1
    if value_range < EXPECTED_DATASET_SIZE + TARGETS_PER_KIND:
        raise ValueError("The value range is too small to generate a dataset.")

    rng = random.Random(seed)
    if allow_duplicates:
        values = [rng.randint(min_value, max_value) for _ in range(EXPECTED_DATASET_SIZE)]
    else:
        values = rng.sample(range(min_value, max_value + 1), EXPECTED_DATASET_SIZE)

    distinct_values = sorted(set(values))
    successful = rng.sample(distinct_values, min(TARGETS_PER_KIND, len(distinct_values)))

    missing_values = [v for v in range(min_value, max_value + 1) if v not in set(values)]
    unsuccessful = rng.sample(missing_values, min(TARGETS_PER_KIND, len(missing_values)))

    return Dataset(
        dataset_id=dataset_id,
        scenario="generated_with_duplicates" if allow_duplicates else "generated_unsorted",
        description=f"Generated dataset (seed={seed}, range={min_value}-{max_value}).",
        values=tuple(values),
        successful_targets=tuple(successful),
        unsuccessful_targets=tuple(unsuccessful),
    )
