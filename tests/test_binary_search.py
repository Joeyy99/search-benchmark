"""Tests for binary search (owner: Derlis).

``InterfaceTest`` runs now. ``BehaviorTest`` is skipped until Derlis implements
``binary_search``; he must remove the ``@unittest.skip`` line afterwards.
The tests use Python's built-in ``sorted`` so they do not depend on
``sort_dataset`` being finished.
"""

import inspect
import typing
import unittest

from search_benchmark.algorithms.binary_search import ALGORITHM_NAME, binary_search
from search_benchmark.algorithms.search_result import SearchResult
from search_benchmark.datasets.loader import load_datasets

# floor(log2(10)) + 1: maximum probes needed for 10 sorted elements.
MAX_COMPARISONS_FOR_TEN_ELEMENTS = 4


class InterfaceTest(unittest.TestCase):
    def test_signature(self) -> None:
        parameters = list(inspect.signature(binary_search).parameters)
        self.assertEqual(parameters, ["sorted_data", "target"])

    def test_return_annotation_is_search_result(self) -> None:
        self.assertIs(typing.get_type_hints(binary_search)["return"], SearchResult)

    def test_algorithm_name_constant(self) -> None:
        self.assertEqual(ALGORITHM_NAME, "binary_search")


@unittest.skip("Pending: Derlis must implement binary_search.")
class BehaviorTest(unittest.TestCase):
    def setUp(self) -> None:
        self.datasets = load_datasets()

    def test_finds_every_successful_target(self) -> None:
        for dataset in self.datasets:
            sorted_values = sorted(dataset.values)
            for target in dataset.successful_targets:
                with self.subTest(dataset=dataset.dataset_id, target=target):
                    result = binary_search(sorted_values, target)
                    self.assertTrue(result.found)
                    self.assertEqual(sorted_values[result.index], target)
                    self.assertGreaterEqual(result.comparisons, 1)
                    self.assertLessEqual(result.comparisons, MAX_COMPARISONS_FOR_TEN_ELEMENTS)
                    self.assertEqual(result.algorithm_name, ALGORITHM_NAME)

    def test_unsuccessful_targets_are_not_found(self) -> None:
        for dataset in self.datasets:
            sorted_values = sorted(dataset.values)
            for target in dataset.unsuccessful_targets:
                with self.subTest(dataset=dataset.dataset_id, target=target):
                    result = binary_search(sorted_values, target)
                    self.assertFalse(result.found)
                    self.assertIsNone(result.index)
                    self.assertLessEqual(result.comparisons, MAX_COMPARISONS_FOR_TEN_ELEMENTS)

    def test_input_is_not_modified(self) -> None:
        data = [1, 2, 3]
        binary_search(data, 2)
        self.assertEqual(data, [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
