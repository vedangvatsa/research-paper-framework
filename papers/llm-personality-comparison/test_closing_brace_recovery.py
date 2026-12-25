import json
import unittest

from closing_brace_reader import extract_literal_ratings
from closing_brace_recovery import recover


class ClosingBraceTests(unittest.TestCase):
    def setUp(self):
        self.values = {str(i): str(i % 5 + 1) for i in range(1, 51)}
        self.unclosed = json.dumps(self.values)[:-1]

    def test_complete_values_survive_one_missing_brace(self):
        expected = {k: int(v) for k, v in self.values.items()}
        self.assertEqual(recover(self.unclosed, "stop")["ratings"], expected)
        self.assertEqual(extract_literal_ratings(self.unclosed, "stop"), expected)
        self.assertIn("closed_missing_final_brace", recover(self.unclosed, "stop")["normalizations"])

    def test_missing_item_is_never_filled(self):
        text = json.dumps({k: v for k, v in self.values.items() if k != "2"})[:-1]
        self.assertIsNone(recover(text, "stop")["ratings"])
        self.assertIsNone(extract_literal_ratings(text, "stop"))

    def test_duplicates_and_invalid_values_are_rejected(self):
        for text in (self.unclosed.replace('"2": "3"', '"1": "3"'), self.unclosed.replace('"1": "2"', '"1": 22'), self.unclosed.replace('"1": "2"', '"1": true')):
            self.assertIsNone(recover(text, "stop")["ratings"])
            self.assertIsNone(extract_literal_ratings(text, "stop"))

    def test_nonfinal_or_incomplete_value_is_not_salvaged(self):
        self.assertIsNone(recover(self.unclosed, "length")["ratings"])
        self.assertIsNone(extract_literal_ratings(self.unclosed, "length"))
        self.assertIsNone(recover(self.unclosed[:-1], "stop")["ratings"])
        self.assertIsNone(extract_literal_ratings(self.unclosed[:-1], "stop"))

    def test_prose_or_nested_alternative_does_not_qualify(self):
        for text in ("An answer: " + self.unclosed, '{"ratings":' + self.unclosed, self.unclosed + ', "alternative": {}'):
            self.assertIsNone(recover(text, "stop")["ratings"])
            self.assertIsNone(extract_literal_ratings(text, "stop"))

    def test_existing_valid_map_keeps_its_values_and_prior_flags(self):
        closed = json.dumps({"ratings": {k: int(v) for k, v in self.values.items()}})
        result = recover(closed, "stop")
        self.assertFalse(result["recovered"])
        self.assertNotIn("closed_missing_final_brace", result["normalizations"])
        self.assertEqual(extract_literal_ratings(closed, "stop"), result["ratings"])

    def test_explicit_nulls_are_preserved_not_replaced(self):
        values = {**self.values, "8": None, "28": "null"}
        text = json.dumps(values)[:-1]
        left, right = recover(text, "stop")["ratings"], extract_literal_ratings(text, "stop")
        self.assertEqual(left, right)
        self.assertIsNone(left["8"])
        self.assertIsNone(left["28"])


if __name__ == "__main__":
    unittest.main()
