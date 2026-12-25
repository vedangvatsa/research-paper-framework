"""Independent format-recovery fixtures, including ambiguous and corrupt inputs."""

import json
import unittest

from recovery import quote_bare_keys, recover


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        self.values = {str(i): i % 5 + 1 for i in range(1, 51)}

    def test_preserves_strict_numeric_and_null_answers(self):
        self.values["8"] = None
        result = recover(json.dumps({"ratings": self.values}), "stop")
        self.assertEqual(result["ratings"], self.values)
        self.assertFalse(result["recovered"])

    def test_unquoted_keys_preserve_all_item_values(self):
        text = "{ratings: {" + ", ".join(f"{k}: {v}" for k, v in self.values.items()) + "}}"
        result = recover(text, "stop")
        self.assertEqual(result["ratings"], self.values)
        self.assertIn("quoted_bare_object_keys", result["normalizations"])

    def test_surrounding_prose_bare_map_and_numeric_strings(self):
        encoded = json.dumps({k: str(v) for k, v in self.values.items()})
        result = recover("Here are the ratings.\n```json\n" + encoded + "\n```\nEnd.", "stop")
        self.assertEqual(result["ratings"], self.values)
        self.assertIn("numeric_string", result["normalizations"])

    def test_integral_float_and_quoted_null(self):
        self.values["3"] = 4.0
        self.values["8"] = "null"
        result = recover(json.dumps({"ratings": self.values}), "COMPLETE")
        self.assertEqual(result["ratings"]["3"], 4)
        self.assertIsNone(result["ratings"]["8"])

    def test_does_not_rewrite_inside_strings(self):
        text = '{"note": "{1: 5, ratings: 3}", "ratings": {1: 2}}'
        repaired, _ = quote_bare_keys(text)
        self.assertEqual(json.loads(repaired)["note"], "{1: 5, ratings: 3}")

    def test_rejects_ambiguous_multiple_answers(self):
        text = json.dumps({"ratings": self.values})
        self.assertIsNone(recover(text + "\nAlternative:\n" + text, "stop")["ratings"])

    def test_rejects_duplicates_without_nested_fallback(self):
        text = json.dumps({"ratings": self.values}).replace('"1": 2', '"1": 2, "1": 5')
        self.assertIsNone(recover(text, "stop")["ratings"])

    def test_never_fills_missing_items_or_coerces_ambiguous_values(self):
        for value in (False, 0, 6, 3.5, "4 or 5", "3 (Very Accurate)", "not applicable"):
            data = {**self.values, "4": value}
            self.assertIsNone(recover(json.dumps({"ratings": data}), "stop")["ratings"])
        data = {k: v for k, v in self.values.items() if k != "50"}
        self.assertIsNone(recover(json.dumps({"ratings": data}), "stop")["ratings"])

    def test_truncated_or_filtered_is_not_recovered(self):
        text = json.dumps({"ratings": self.values})
        for finish in ("length", "max_tokens", "content_filter", None):
            self.assertIsNone(recover(text, finish)["ratings"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
