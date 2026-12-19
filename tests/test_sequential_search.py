"""Tests for sequential search (owner: David).

``InterfaceTest`` checks the agreed signature and runs now.
``BehaviorTest`` is skipped until David implements the algorithm. When he does,
he must REMOVE the ``@unittest.skip`` line so the tests become active.
"""

import inspect
import typing
import unittest

from search_benchmark.algorithms.search_result import SearchResult
from search_benchmark.algorithms.sequential_search import ALGORITHM_NAME, sequential_search
from search_benchmark.datasets.loader import load_datasets


class InterfaceTest(unittest.TestCase):
    def test_signature(self) -> None:
        parameters = list(inspect.signature(sequential_search).parameters)
        self.assertEqual(parameters, ["data", "target"])

    def test_return_annotation_is_search_result(self) -> None:
        self.assertIs(typing.get_type_hints(sequential_search)["return"], SearchResult)

    def test_algorithm_name_constant(self) -> None:
        self.assertEqual(ALGORITHM_NAME, "sequential_search")


@unittest.skip("Pending: David must implement sequential_search.")
class BehaviorTest(unittest.TestCase):
    def setUp(self) -> None:
        self.datasets = load_datasets()

    def test_finds_first_occurrence_of_every_successful_target(self) -> None:
        for dataset in self.datasets:
            for target in dataset.successful_targets:
                with self.subTest(dataset=dataset.dataset_id, target=target):
                    result = sequential_search(dataset.values, target)
                    self.assertTrue(result.found)
                    self.assertEqual(result.index, list(dataset.values).index(target))
                    self.assertEqual(result.comparisons, result.index + 1)
                    self.assertEqual(result.algorithm_name, ALGORITHM_NAME)

    def test_unsuccessful_targets_compare_every_element(self) -> None:
        for dataset in self.datasets:
            for target in dataset.unsuccessful_targets:
                with self.subTest(dataset=dataset.dataset_id, target=target):
                    result = sequential_search(dataset.values, target)
                    self.assertFalse(result.found)
                    self.assertIsNone(result.index)
                    self.assertEqual(result.comparisons, len(dataset.values))

    def test_input_is_not_modified(self) -> None:
        data = [3, 1, 2]
        sequential_search(data, 2)
        self.assertEqual(data, [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
