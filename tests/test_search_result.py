"""Tests for the shared SearchResult structure and the metrics record."""

import unittest

from search_benchmark.algorithms.search_result import SearchResult
from search_benchmark.benchmark.metrics import SearchMetrics


class SearchResultTest(unittest.TestCase):
    def test_successful_result(self) -> None:
        result = SearchResult("sequential_search", 5, True, 2, 3)
        self.assertTrue(result.found)
        self.assertEqual(result.index, 2)

    def test_unsuccessful_result(self) -> None:
        result = SearchResult("binary_search", 5, False, None, 4)
        self.assertFalse(result.found)
        self.assertIsNone(result.index)

    def test_found_without_index_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            SearchResult("binary_search", 5, True, None, 1)

    def test_not_found_with_index_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            SearchResult("binary_search", 5, False, 3, 1)

    def test_negative_comparisons_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            SearchResult("binary_search", 5, False, None, -1)


class SearchMetricsTest(unittest.TestCase):
    def test_from_search_result_copies_all_fields(self) -> None:
        result = SearchResult("sequential_search", 42, True, 0, 1)
        metrics = SearchMetrics.from_search_result("dataset_01", result, elapsed_ns=1500)
        self.assertEqual(metrics.algorithm_name, "sequential_search")
        self.assertEqual(metrics.dataset_id, "dataset_01")
        self.assertEqual(metrics.target, 42)
        self.assertTrue(metrics.found)
        self.assertEqual(metrics.index, 0)
        self.assertEqual(metrics.comparisons, 1)
        self.assertEqual(metrics.elapsed_ns, 1500)


if __name__ == "__main__":
    unittest.main()
