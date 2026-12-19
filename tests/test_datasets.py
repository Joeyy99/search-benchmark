"""Tests for dataset loading, validation and generation."""

import json
import tempfile
import unittest
from pathlib import Path

from search_benchmark.datasets.generator import generate_dataset
from search_benchmark.datasets.loader import (
    DEFAULT_DATASETS_PATH,
    DatasetValidationError,
    load_datasets,
    validate_datasets,
)
from search_benchmark.datasets.models import EXPECTED_DATASET_SIZE, Dataset


def make_dataset(dataset_id: str = "test_01", values=None) -> Dataset:
    """Build a small valid dataset; tests modify one aspect at a time."""
    if values is None:
        values = tuple(range(1, 11))
    return Dataset(
        dataset_id=dataset_id,
        scenario="sorted",
        description="Test dataset.",
        values=tuple(values),
        successful_targets=(1,),
        unsuccessful_targets=(99,),
    )


class SampleDatasetsTest(unittest.TestCase):
    """The shipped JSON file must be valid and cover the required scenarios."""

    def setUp(self) -> None:
        self.datasets = load_datasets()

    def test_file_loads_successfully(self) -> None:
        self.assertTrue(DEFAULT_DATASETS_PATH.exists())
        self.assertGreaterEqual(len(self.datasets), 5)

    def test_every_dataset_has_exactly_ten_elements(self) -> None:
        for dataset in self.datasets:
            with self.subTest(dataset=dataset.dataset_id):
                self.assertEqual(len(dataset.values), EXPECTED_DATASET_SIZE)

    def test_every_value_is_an_integer(self) -> None:
        for dataset in self.datasets:
            for value in dataset.values + dataset.all_targets:
                with self.subTest(dataset=dataset.dataset_id, value=value):
                    self.assertIsInstance(value, int)
                    self.assertNotIsInstance(value, bool)

    def test_identifiers_are_unique(self) -> None:
        identifiers = [dataset.dataset_id for dataset in self.datasets]
        self.assertEqual(len(identifiers), len(set(identifiers)))

    def test_targets_match_their_kind(self) -> None:
        for dataset in self.datasets:
            with self.subTest(dataset=dataset.dataset_id):
                self.assertTrue(dataset.successful_targets)
                self.assertTrue(dataset.unsuccessful_targets)
                for target in dataset.successful_targets:
                    self.assertIn(target, dataset.values)
                for target in dataset.unsuccessful_targets:
                    self.assertNotIn(target, dataset.values)

    def test_required_scenarios_are_present(self) -> None:
        by_id = {dataset.dataset_id: dataset.values for dataset in self.datasets}
        unsorted = [v for v in by_id.values() if list(v) != sorted(v)]
        self.assertTrue(unsorted, "An unsorted dataset is required.")
        self.assertTrue(
            any(list(v) == sorted(v) and len(set(v)) == len(v) for v in by_id.values()),
            "An already sorted dataset is required.",
        )
        self.assertTrue(
            any(list(v) == sorted(v, reverse=True) for v in by_id.values()),
            "A reverse-sorted dataset is required.",
        )
        self.assertTrue(
            any(len(set(v)) < len(v) for v in by_id.values()),
            "A dataset with repeated values is required.",
        )


class ValidationTest(unittest.TestCase):
    """validate_datasets must reject every kind of invalid input."""

    def test_accepts_valid_datasets(self) -> None:
        validate_datasets([make_dataset("a"), make_dataset("b")])

    def test_rejects_nine_elements(self) -> None:
        with self.assertRaises(DatasetValidationError):
            validate_datasets([make_dataset(values=range(1, 10))])

    def test_rejects_eleven_elements(self) -> None:
        with self.assertRaises(DatasetValidationError):
            validate_datasets([make_dataset(values=range(1, 12))])

    def test_rejects_non_integer_values(self) -> None:
        values = list(range(1, 10)) + [10.5]
        with self.assertRaises(DatasetValidationError):
            validate_datasets([make_dataset(values=values)])

    def test_rejects_boolean_values(self) -> None:
        values = list(range(2, 11)) + [True]
        with self.assertRaises(DatasetValidationError):
            validate_datasets([make_dataset(values=values)])

    def test_rejects_duplicate_identifiers(self) -> None:
        with self.assertRaises(DatasetValidationError):
            validate_datasets([make_dataset("same"), make_dataset("same")])

    def test_rejects_empty_collection(self) -> None:
        with self.assertRaises(DatasetValidationError):
            validate_datasets([])

    def test_rejects_successful_target_missing_from_data(self) -> None:
        dataset = Dataset("x", "sorted", "d", tuple(range(1, 11)), (500,), (99,))
        with self.assertRaises(DatasetValidationError):
            validate_datasets([dataset])

    def test_rejects_unsuccessful_target_present_in_data(self) -> None:
        dataset = Dataset("x", "sorted", "d", tuple(range(1, 11)), (1,), (5,))
        with self.assertRaises(DatasetValidationError):
            validate_datasets([dataset])


class LoaderErrorsTest(unittest.TestCase):
    """load_datasets must fail with a clear error for bad files."""

    def test_missing_file(self) -> None:
        with self.assertRaises(DatasetValidationError):
            load_datasets(Path("does-not-exist.json"))

    def test_invalid_json_and_wrong_size_in_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            broken = Path(folder) / "broken.json"
            broken.write_text("{ not json", encoding="utf-8")
            with self.assertRaises(DatasetValidationError):
                load_datasets(broken)

            short = Path(folder) / "short.json"
            short.write_text(
                json.dumps(
                    {
                        "datasets": [
                            {
                                "id": "short",
                                "scenario": "sorted",
                                "description": "Only nine values.",
                                "values": list(range(1, 10)),
                                "successful_targets": [1],
                                "unsuccessful_targets": [99],
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            with self.assertRaises(DatasetValidationError):
                load_datasets(short)


class GeneratorTest(unittest.TestCase):
    """The generator must be deterministic and respect the 10-element rule."""

    def test_same_seed_produces_same_dataset(self) -> None:
        self.assertEqual(generate_dataset("a", seed=7), generate_dataset("a", seed=7))

    def test_different_seeds_produce_different_values(self) -> None:
        first = generate_dataset("a", seed=1)
        second = generate_dataset("a", seed=2)
        self.assertNotEqual(first.values, second.values)

    def test_generated_dataset_has_ten_valid_elements(self) -> None:
        for allow_duplicates in (False, True):
            with self.subTest(allow_duplicates=allow_duplicates):
                dataset = generate_dataset("g", seed=3, allow_duplicates=allow_duplicates)
                self.assertEqual(len(dataset.values), EXPECTED_DATASET_SIZE)
                validate_datasets([dataset])

    def test_without_duplicates_all_values_are_different(self) -> None:
        dataset = generate_dataset("g", seed=5, allow_duplicates=False)
        self.assertEqual(len(set(dataset.values)), EXPECTED_DATASET_SIZE)

    def test_too_small_range_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            generate_dataset("g", seed=1, min_value=1, max_value=5)


if __name__ == "__main__":
    unittest.main()
