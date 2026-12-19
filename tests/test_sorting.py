"""Tests for sorting (owner: Derlis).

``InterfaceTest`` runs now. ``BehaviorTest`` is skipped until Derlis implements
``sort_dataset``; he must remove the ``@unittest.skip`` line afterwards.
"""

import inspect
import unittest

from search_benchmark.algorithms.sorting import sort_dataset
from search_benchmark.datasets.loader import load_datasets


class InterfaceTest(unittest.TestCase):
    def test_signature(self) -> None:
        parameters = list(inspect.signature(sort_dataset).parameters)
        self.assertEqual(parameters, ["values"])


@unittest.skip("Pending: Derlis must implement sort_dataset.")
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


if __name__ == "__main__":
    unittest.main()
