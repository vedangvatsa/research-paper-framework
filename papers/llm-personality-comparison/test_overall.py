"""Tests for the consequential full-study reporting and support choices."""

import unittest

from analyze_overall import cutoff
from overall_details import common_agreement


class OverallReportingTests(unittest.TestCase):
    def test_three_observation_floor_is_not_a_universal_majority(self):
        self.assertEqual([cutoff(n) for n in (3, 5, 10)], [3, 3, 5])
        self.assertEqual(cutoff(10, .4), 4)
        self.assertEqual(cutoff(5, .4), 3)
        self.assertEqual(cutoff(3, .4), 3)

    def test_agreement_weights_items_not_number_of_answer_pairs(self):
        maps = {"a": [{1: 1, 2: 1}, {1: 1, 2: 2}, {1: 1, 2: None}],
                "b": [{1: 1, 2: 4}, {1: 2, 2: 4}]}
        support, values = common_agreement(maps, {"a": {1, 2}, "b": {1, 2}}, {"a": "A", "b": "B"})
        self.assertEqual(support, [1, 2])
        self.assertEqual([r["agreement"] for r in values], [.5, .5])

    def test_no_repeat_support_does_not_erase_other_models_intersection(self):
        maps = {"a": [{1: 1}, {1: 1}], "b": [{1: None}]}
        support, values = common_agreement(maps, {"a": {1}, "b": set()}, {"a": "A", "b": "B"})
        self.assertEqual(support, [1])
        self.assertEqual([r["model_id"] for r in values], ["a"])

    def test_empty_intersection_does_not_fabricate_agreement(self):
        support, values = common_agreement({}, {"a": set()}, {"a": "A"})
        self.assertEqual((support, values), ([], []))


if __name__ == "__main__":
    unittest.main()
