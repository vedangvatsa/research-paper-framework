"""Independent known-answer, corruption, and money/resume tests. No live API calls."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import collect
from api_support import ROOT
from prepare_study import digest
from scoring import TRAITS, score, validate

KEYS = {
    "Extraversion": ([1, 11, 21, 31, 41], [6, 16, 26, 36, 46]),
    "Agreeableness": ([7, 17, 27, 37, 42, 47], [2, 12, 22, 32]),
    "Conscientiousness": ([3, 13, 23, 33, 43, 48], [8, 18, 28, 38]),
    "Emotional Stability": ([9, 19], [4, 14, 24, 29, 34, 39, 44, 49]),
    "Intellect/Imagination": ([5, 15, 25, 35, 40, 45, 50], [10, 20, 30]),
}


class StudyTests(unittest.TestCase):
    def setUp(self):
        self.items = json.loads((ROOT.parent / "llm-personality-profiles/audit/official_items.json").read_text())
        self.neutral = {str(i): 3 for i in range(1, 51)}

    def test_instrument_against_independent_key(self):
        self.assertEqual([i["id"] for i in self.items], list(range(1, 51)))
        for trait, (positive, negative) in KEYS.items():
            self.assertEqual([i["id"] for i in self.items if i["trait"] == trait and i["positive"]], positive)
            self.assertEqual([i["id"] for i in self.items if i["trait"] == trait and not i["positive"]], negative)

    def test_known_answer_all_fives(self):
        actual = score({str(i): 5 for i in range(1, 51)}, self.items)
        self.assertEqual([actual[t]["mean"] for t in TRAITS], [3, 3.4, 3.4, 1.8, 3.8])

    def test_closed_form_nonconstant_ratings(self):
        ratings = {str(i): 1 + (i * i + 3 * i) % 5 for i in range(1, 51)}
        actual = score(ratings, self.items)
        for trait, (positive, negative) in KEYS.items():
            expected = (sum(ratings[str(i)] for i in positive) + 6 * len(negative) - sum(ratings[str(i)] for i in negative)) / 10
            self.assertEqual(actual[trait]["mean"], expected)

    def test_null_withholds_only_affected_domain(self):
        self.neutral["1"] = None
        result = score(self.neutral, self.items)
        self.assertIsNone(result["Extraversion"]["mean"])
        self.assertEqual(result["Extraversion"]["numeric_items"], 9)
        self.assertTrue(all(result[t]["mean"] == 3 for t in TRAITS[1:]))

    def test_valid_nulls_and_single_code_fence(self):
        self.neutral["42"] = None
        text = "```json\n" + json.dumps({"ratings": self.neutral}) + "\n```"
        parsed = validate(text, "stop")
        self.assertEqual(parsed["null_items"], 1)
        self.assertTrue(parsed["code_fence_removed"])

    def test_corrupt_values_ids_duplicates_and_truncation(self):
        for invalid in (True, False, 0, 6, 2.5, "3", float("nan")):
            values = {**self.neutral, "3": invalid}
            self.assertNotEqual(validate(json.dumps({"ratings": values}), "stop")["status"], "valid")
        text = json.dumps({"ratings": self.neutral})
        self.assertEqual(validate(text, "length")["status"], "truncated")
        self.assertNotEqual(validate(text.replace('"1": 3', '"1": 3, "1": 4'), "stop")["status"], "valid")
        for values in ({**self.neutral, "51": 3}, {k: v for k, v in self.neutral.items() if k != "1"}):
            self.assertNotEqual(validate(json.dumps({"ratings": values}), "stop")["status"], "valid")

    def test_budget_includes_interrupted_and_failed_calls(self):
        attempts = [{"reserved_usd": .1}, {"reserved_usd": .2, "budget_usd": .05}]
        self.assertAlmostEqual(collect.budget_total(attempts), .15)
        collect.authorize(.45, .03, .48)
        with self.assertRaises(RuntimeError):
            collect.authorize(.45, .031, .48)
        with self.assertRaises(RuntimeError):
            collect.authorize(float("nan"), .01, .48)

    def test_no_retry_of_substantive_malformed_or_refused_answer(self):
        for code in (200, 400, 401, 403, 404, 422):
            self.assertFalse(collect.eligible_retry(code))
        for code in (0, 429, 500, 503):
            self.assertTrue(collect.eligible_retry(code))
        self.assertEqual(collect.retry_delay({"retry-after": "90"}), 90)

    def test_resume_never_reissues_completed_administration(self):
        model = {"payload": {"messages": [{"role": "user", "content": "fixture"}]}}
        with tempfile.TemporaryDirectory() as directory:
            data = Path(directory)
            (data / "runs").mkdir()
            record = {"request_sha256": digest(model["payload"]), "unit": "fixture"}
            (data / "runs/fixture.json").write_text(json.dumps(record))
            with patch.object(collect, "DATA", data), patch.object(collect, "request") as network:
                result, ran = collect.run_unit({}, model, "setup", 0, "fixture")
                self.assertFalse(ran)
                self.assertEqual(result, record)
                network.assert_not_called()

    def test_interrupted_request_is_not_replayed_or_refunded(self):
        model = {"id": "test", "payload": {"model": "fixture"}}
        with tempfile.TemporaryDirectory() as directory:
            data = Path(directory)
            (data / "attempts").mkdir()
            record = {"id": "attempt1", "unit": "fixture", "reserved_usd": .02}
            (data / "attempts/attempt1.json").write_text(json.dumps(record))
            with patch.object(collect, "DATA", data), patch.object(collect, "request") as network, patch.object(collect.time, "sleep"):
                result, ran = collect.run_unit({}, model, "setup", 0, "fixture")
                self.assertEqual(result["validation"]["status"], "interrupted_unknown")
                self.assertEqual(collect.budget_total(collect.attempt_records()), .02)
                network.assert_not_called()

    def test_insufficient_budget_prevents_network_call(self):
        model = {"id": "test", "service": "groq", "payload": {
            "messages": [{"role": "user", "content": "fixture"}], "max_tokens": 50},
            "price_per_token": {"prompt": .001, "completion": .001}}
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(collect, "DATA", Path(directory)), patch.object(collect, "request") as network:
                with self.assertRaises(RuntimeError):
                    collect.run_unit({"operating_cap_usd": .01}, model, "setup", 0, "fixture")
                network.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
