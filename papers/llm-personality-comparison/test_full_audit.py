"""Adversarial tests for the independent audit, separate from the study parser."""

import json
import unittest
from fractions import Fraction

from full_audit import check_profile, exact_scores, exact_summary, indexed
from independent_reader import extract_literal_ratings
from validated_recovery import recover as validated_recover


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.values = {str(i): i % 5 + 1 for i in range(1, 51)}

    def test_literal_reader_accepts_allowed_syntax(self):
        text = 'A heading\n{ratings: {' + ', '.join(f'{k}: "{v}"' for k, v in self.values.items()) + '}}\nA footer'
        self.assertEqual(extract_literal_ratings(text, "stop"), self.values)

    def test_nested_alternative_is_ambiguous(self):
        text = json.dumps({"ratings": self.values, "alternative": {"ratings": {**self.values, "1": 5}}})
        self.assertIsNone(extract_literal_ratings(text, "stop"))

    def test_current_analysis_guard_rejects_nested_alternative(self):
        text = json.dumps({"ratings": self.values, "alternative": {"ratings": {**self.values, "1": 5}}})
        self.assertIsNone(validated_recover(text, "stop")["ratings"])
        self.assertEqual(validated_recover(json.dumps({"ratings": self.values}), "stop")["ratings"], self.values)

    def test_duplicate_keys_and_truncation_fail(self):
        text = json.dumps({"ratings": self.values})
        self.assertIsNone(extract_literal_ratings(text.replace('"1": 2', '"1": 2, "1": 3'), "stop"))
        self.assertIsNone(extract_literal_ratings(text, "length"))

    def test_true_null_and_boolean_are_distinct(self):
        values = {**self.values, "1": None}
        self.assertEqual(extract_literal_ratings(json.dumps({"ratings": values}), "COMPLETE"), values)
        self.assertIsNone(extract_literal_ratings(json.dumps({"ratings": {**values, "1": True}}), "stop"))

    def test_exact_scoring_known_answers(self):
        scores = exact_scores({str(i): 5 for i in range(1, 51)})
        self.assertEqual(list(scores.values()), [Fraction(3), Fraction(17, 5), Fraction(17, 5), Fraction(9, 5), Fraction(19, 5)])

    def test_false_comparison_value_is_detected(self):
        expected = exact_summary([Fraction(2), Fraction(4)])
        check_profile({"n": "2", "mean": "3", "sd": str(2 ** .5)}, expected)
        with self.assertRaises(AssertionError):
            check_profile({"n": "2", "mean": "3.1", "sd": str(2 ** .5)}, expected)

    def test_duplicate_export_rows_are_detected(self):
        with self.assertRaises(AssertionError):
            indexed([{"id": "1"}, {"id": "1"}], ("id",))


if __name__ == "__main__":
    unittest.main(verbosity=2)
