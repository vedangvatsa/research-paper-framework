import unittest
from fractions import Fraction

from reader_review_analysis import common_agreement
from reporting import rounded


class ReaderReviewTests(unittest.TestCase):
    def test_halfway_displays_follow_one_decimal_rule(self):
        self.assertEqual(rounded(Fraction(177, 40)), "4.43")
        self.assertEqual(rounded(4.425), "4.43")
        self.assertEqual(rounded(4.025), "4.03")
        self.assertEqual(rounded(Fraction(59, 200)), "0.30")
        self.assertEqual(rounded(Fraction(-59, 200)), "-0.30")

    def test_restricted_item_support_changes_only_the_comparison_set(self):
        observations = {"a": {1: [1, 1, 2], 2: [5, 5, 5]},
                        "b": {1: [2, 2, 2], 2: [None, None, 4]},
                        "c": {1: [None, None, 3], 2: [None, None, None]}}
        common, values, excluded = common_agreement(observations)
        self.assertEqual(common, [1])
        self.assertEqual(values["a"]["agreement"], Fraction(1, 3))
        self.assertEqual(values["b"]["agreement"], 1)
        self.assertEqual(excluded, ["c"])

    def test_nulls_are_not_numeric_agreement(self):
        common, values, _ = common_agreement({"a": {1: [None, None, 1, 2]}, "b": {1: [1, 1]}})
        self.assertEqual(common, [1])
        self.assertEqual(values["a"]["agreement"], 0)
        self.assertEqual(values["a"]["minimum_item_n"], 2)

    def test_disjoint_support_has_no_invented_agreement(self):
        common, values, _ = common_agreement({"a": {1: [1, 1], 2: [None]}, "b": {1: [None], 2: [1, 1]}})
        self.assertEqual(common, [])
        self.assertIsNone(values["a"]["agreement"])
        self.assertIsNone(values["b"]["agreement"])

    def test_nonfinite_display_is_rejected(self):
        with self.assertRaises(ValueError):
            rounded(float("nan"))


if __name__ == "__main__":
    unittest.main()
