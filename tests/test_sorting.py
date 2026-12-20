"""Tests for sorting (owner: Joel)."""

import inspect
import unittest

from search_benchmark.algorithms.sorting import sort_dataset
from search_benchmark.datasets.loader import load_datasets


class InterfaceTest(unittest.TestCase):
    def test_signature(self) -> None:
        parameters = list(inspect.signature(sort_dataset).parameters)
        self.assertEqual(parameters, ["values"])


class BehaviorTest(unittest.TestCase):
    def setUp(self) -> None:
        self.datasets = load_datasets()

    def test_result_is_ascending_and_keeps_all_elements(self) -> None:
        for dataset in self.datasets:
            with self.subTest(dataset=dataset.dataset_id):
                result = sort_dataset(dataset.values)
                self.assertEqual(result, sorted(dataset.values))

    def test_repeated_values_are_preserved(self) -> None:
        self.assertEqual(sort_dataset([4, 8, 4, 8, 4]), [4, 4, 4, 8, 8])

    def test_input_is_not_modified(self) -> None:
        data = [3, 1, 2]
        result = sort_dataset(data)
        self.assertEqual(data, [3, 1, 2])
        self.assertIsNot(result, data)


class EdgeCaseTest(unittest.TestCase):
    def test_empty_input_returns_empty_list(self) -> None:
        self.assertEqual(sort_dataset([]), [])

    def test_single_element(self) -> None:
        self.assertEqual(sort_dataset([7]), [7])

    def test_already_sorted_input(self) -> None:
        self.assertEqual(sort_dataset([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reverse_sorted_input(self) -> None:
        self.assertEqual(sort_dataset([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_negative_values_and_zero(self) -> None:
        self.assertEqual(sort_dataset([3, -1, 0, -7, 2]), [-7, -1, 0, 2, 3])

    def test_all_values_equal(self) -> None:
        self.assertEqual(sort_dataset([5, 5, 5, 5]), [5, 5, 5, 5])

    def test_tuple_input_returns_a_list(self) -> None:
        result = sort_dataset((9, 3, 6))
        self.assertIsInstance(result, list)
        self.assertEqual(result, [3, 6, 9])


if __name__ == "__main__":
    unittest.main()