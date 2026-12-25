#!/usr/bin/env python3
"""Sanity and arithmetic tests for reviewer_upgrades outputs."""

import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
UPG = ROOT / "results/overall/reviewer_upgrades"


class ReviewerUpgradesTests(unittest.TestCase):
    def setUp(self):
        self.summary = json.loads((UPG / "summary.json").read_text())

    def test_item_position_partition_sums_to_23000(self):
        with (UPG / "missingness_decomposition.csv").open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 275)
        num = sum(int(r["numeric"]) for r in rows)
        nul = sum(int(r["explicit_null"]) for r in rows)
        inf = sum(int(r["infra_or_invalid"]) for r in rows)
        self.assertEqual(num, 17940)
        self.assertEqual(nul, 3160)
        self.assertEqual(inf, 1900)
        self.assertEqual(num + nul + inf, 23000)

    def test_format_recovery_total_and_rules_sum(self):
        self.assertEqual(self.summary["format_recovery_total"], 57)
        self.assertEqual(sum(self.summary["format_recovery_rules"].values()), 57)
        self.assertEqual(self.summary["strict_parser_dropped_total"], 21)
        self.assertEqual(sum(self.summary["strict_parser_dropped_by_model"].values()), 21)

    def test_keying_balance_sums_to_ten_per_domain(self):
        for trait, counts in self.summary["keying_balance"].items():
            self.assertEqual(counts["positive_items"] + counts["negative_items"], 10, trait)
        self.assertEqual(self.summary["keying_balance"]["Emotional Stability"]["negative_items"], 8)
        self.assertEqual(self.summary["keying_balance"]["Intellect/Imagination"]["positive_items"], 7)

    def test_cohort_stats_sum_to_panel(self):
        cs = self.summary["cohort_stats"]
        self.assertEqual(sum(v["models"] for v in cs.values()), 55)
        self.assertEqual(sum(v["complete_profiles"] for v in cs.values()), 22)
        self.assertEqual(sum(v["eligible_cells"] for v in cs.values()), 178)
        self.assertEqual(sum(v["zero_sd_cells"] for v in cs.values()), 21)

    def test_agreement_bounds_and_llama_noise(self):
        with (UPG / "agreement_and_distributions.csv").open() as f:
            rows = {r["model_id"]: r for r in csv.DictReader(f)}
        llama = rows["m26"]
        self.assertAlmostEqual(float(llama["raw_agreement"]), 0.255333, places=4)
        self.assertAlmostEqual(float(llama["marginal_chance_pe"]), 0.253, places=2)
        self.assertLess(float(llama["approx_kappa"]), 0.02)
        gemma = rows["m23"]
        self.assertEqual(int(gemma["c5"]), 0)
        self.assertGreater(float(gemma["approx_kappa"]), 0.94)

    def test_bounds_partition(self):
        self.assertEqual(len(self.summary["complete_profiles_failing_bounds"]), 5)
        self.assertEqual(len(self.summary["incomplete_profiles_passing_bounds"]), 9)
        self.assertEqual(22 - 5 + 9, 26)


if __name__ == "__main__":
    unittest.main()
