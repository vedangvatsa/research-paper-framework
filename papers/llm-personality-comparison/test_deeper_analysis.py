import unittest
from fractions import Fraction

from deeper_analysis import completion_bounds, dominates, subset_order_counts


class DeeperAnalysisTests(unittest.TestCase):
    def test_higher_linear_mean_need_not_survive_monotone_recoding(self):
        left, right = [3, 3], [1, 4]
        self.assertGreater(sum(left), sum(right))
        self.assertFalse(dominates(left, right)[0])
        recode = {1: 1, 2: 1.1, 3: 1.2, 4: 4.9, 5: 5}
        self.assertLess(sum(recode[v] for v in left), sum(recode[v] for v in right))

    def test_dominance_allows_tied_cuts_but_requires_a_strict_one(self):
        self.assertTrue(dominates([4, 5], [1, 2])[0])
        self.assertFalse(dominates([1, 3, 5], [1, 3, 5])[0])

    def test_comparison_retains_duplicate_subsets_and_ties(self):
        self.assertEqual(subset_order_counts([2, 2, 4], [2, 3]), (2, 2, 2))

    def test_no_known_rating_has_full_scale_bounds(self):
        self.assertEqual(completion_bounds([], 10), (Fraction(1), Fraction(5)))

    def test_partial_bounds_use_planned_positions_not_numeric_count(self):
        self.assertEqual(completion_bounds([2, 4], 4), (Fraction(2), Fraction(4)))
        self.assertEqual(completion_bounds([2, 4], 2), (Fraction(3), Fraction(3)))
        with self.assertRaises(AssertionError):
            completion_bounds([2, 4], 1)


if __name__ == "__main__":
    unittest.main()
