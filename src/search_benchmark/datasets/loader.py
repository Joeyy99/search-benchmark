"""Loading and validation of datasets stored in JSON."""

import json
from pathlib import Path
from typing import Any, Sequence

from search_benchmark.datasets.models import EXPECTED_DATASET_SIZE, Dataset

# <repo root>/data/datasets/sample_datasets.json
DEFAULT_DATASETS_PATH = (
    Path(__file__).resolve().parents[3] / "data" / "datasets" / "sample_datasets.json"
)


class DatasetValidationError(ValueError):
    """Raised when a dataset file or dataset content is invalid."""


def _is_integer(value: Any) -> bool:
    """Return True for real integers (``bool`` is not accepted)."""
    return isinstance(value, int) and not isinstance(value, bool)


def _build_dataset(raw: Any) -> Dataset:
    """Convert one raw JSON object into a ``Dataset``."""
    required_keys = (
        "id",
        "scenario",
        "description",
        "values",
        "successful_targets",
        "unsuccessful_targets",
    )
    if not isinstance(raw, dict):
        raise DatasetValidationError("Each dataset must be a JSON object.")
    for key in required_keys:
        if key not in raw:
            raise DatasetValidationError(f"Dataset is missing the key '{key}'.")
    for key in ("values", "successful_targets", "unsuccessful_targets"):
        if not isinstance(raw[key], list):
            raise DatasetValidationError(f"Key '{key}' must be a list.")
    return Dataset(
        dataset_id=raw["id"],
        scenario=raw["scenario"],
        description=raw["description"],
        values=tuple(raw["values"]),
        successful_targets=tuple(raw["successful_targets"]),
        unsuccessful_targets=tuple(raw["unsuccessful_targets"]),
    )


def validate_datasets(datasets: Sequence[Dataset]) -> None:
    """Validate a collection of datasets.

    Checks that:
        * there is at least one dataset;
        * identifiers are non-empty strings and unique;
        * every dataset has exactly ``EXPECTED_DATASET_SIZE`` values;
        * every value and target is an integer;
        * successful targets exist in the values and unsuccessful ones do not.

    Raises:
        DatasetValidationError: On the first problem found.
    """
    if not datasets:
        raise DatasetValidationError("At least one dataset is required.")

    seen_ids: set[str] = set()
    for dataset in datasets:
        identifier = dataset.dataset_id
        if not isinstance(identifier, str) or not identifier:
            raise DatasetValidationError("Dataset id must be a non-empty string.")
        if identifier in seen_ids:
            raise DatasetValidationError(f"Duplicate dataset id: '{identifier}'.")
        seen_ids.add(identifier)

        if len(dataset.values) != EXPECTED_DATASET_SIZE:
            raise DatasetValidationError(
                f"Dataset '{identifier}' has {len(dataset.values)} elements; "
                f"exactly {EXPECTED_DATASET_SIZE} are required."
            )
        for value in dataset.values + dataset.all_targets:
            if not _is_integer(value):
                raise DatasetValidationError(
                    f"Dataset '{identifier}' contains a non-integer value: {value!r}."
                )
        for target in dataset.successful_targets:
            if target not in dataset.values:
                raise DatasetValidationError(
                    f"Dataset '{identifier}': successful target {target} is not in the data."
                )
        for target in dataset.unsuccessful_targets:
            if target in dataset.values:
                raise DatasetValidationError(
                    f"Dataset '{identifier}': unsuccessful target {target} is in the data."
                )


def load_datasets(path: Path = DEFAULT_DATASETS_PATH) -> list[Dataset]:
    """Load datasets from a JSON file and validate them.

    The JSON file must contain an object with a ``"datasets"`` list.

    Raises:
        DatasetValidationError: If the file is missing, is not valid JSON, or
            its content is invalid.
    """
    try:
        with open(path, encoding="utf-8") as file:
            content = json.load(file)
    except FileNotFoundError as error:
        raise DatasetValidationError(f"Dataset file not found: {path}") from error
    except json.JSONDecodeError as error:
        raise DatasetValidationError(f"Dataset file is not valid JSON: {error}") from error

    if not isinstance(content, dict) or not isinstance(content.get("datasets"), list):
        raise DatasetValidationError("The JSON file must contain a 'datasets' list.")

    datasets = [_build_dataset(raw) for raw in content["datasets"]]
    validate_datasets(datasets)
    return datasets
