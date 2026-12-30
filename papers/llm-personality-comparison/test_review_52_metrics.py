import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
UPGRADES = ROOT / "results/overall/reviewer_upgrades"


class Review52MetricsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.summary = json.loads((UPGRADES / "review_52_summary.json").read_text())

    def test_position_and_administration_partition(self) -> None:
        self.assertEqual(self.summary["planned_positions"], 23000)
        pos = self.summary["position_statuses"]
        self.assertEqual(sum(pos.values()), 23000)
        self.assertEqual(pos["numeric"], 17940)
        self.assertEqual(pos["explicit_null"], 3160)
        self.assertEqual(sum(pos.values()) - pos["numeric"], 5060)

        adm = self.summary["administration_statuses"]
        self.assertEqual(sum(adm.values()), 460)
        self.assertEqual(sum(self.summary["truncated_by_model"].values()), 9)

    def test_agreement_and_weighted_kappa_bounds(self) -> None:
        ad = self.summary["agreement_distributions"]
        self.assertEqual(ad["approx_kappa"]["n"], 53)
        self.assertAlmostEqual(ad["approx_kappa"]["median"], 0.5847, places=3)
        self.assertEqual(ad["weighted_kappa_linear"]["n"], 53)
        self.assertEqual(ad["weighted_po_linear"]["n"], 53)
        self.assertGreaterEqual(ad["weighted_po_linear"]["median"], ad["raw_agreement_po"]["median"])
        self.assertLessEqual(ad["raw_agreement_po"]["max"], 1.0)

    def test_complete_profile_count_and_table_a1(self) -> None:
        self.assertEqual(self.summary["complete_profiles_count"], 22)
        with (UPGRADES / "table_a1_complete_profiles.csv").open(newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 22)
        for r in rows:
            for col in ("E_mean", "A_mean", "C_mean", "ES_mean", "I_mean"):
                val = float(r[col])
                self.assertGreaterEqual(val, 1.0)
                self.assertLessEqual(val, 5.0)

    def test_separated_bounds_consistency(self) -> None:
        with (UPGRADES / "separated_completion_bounds.csv").open(newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 275)
        for r in rows:
            if r["null_only_width"] != "":
                self.assertLessEqual(float(r["null_only_width"]), float(r["total_width"]) + 1e-6)
                self.assertLessEqual(float(r["null_only_lower"]), float(r["null_only_upper"]) + 1e-6)

    def test_ontological_grouping_covers_all_50_items(self) -> None:
        with (UPGRADES / "ontological_item_missingness.csv").open(newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 50)
        cats = self.summary["ontological_item_missingness"]["categories"]
        self.assertEqual(sum(v["items"] for v in cats.values()), 50)

    def test_pair_stability_ties_and_below_45(self) -> None:
        pst = self.summary["pair_stability_ties"]
        self.assertEqual(pst["evaluable_pairs"], 1899)
        self.assertEqual(pst["pairs_below_45_pct_count"], len(pst["pairs_below_45_pct"]))
        self.assertGreater(pst["pairs_below_45_pct_count"], 0)
        for p in pst["pairs_below_45_pct"]:
            self.assertLess(p["full_order_retained"], 0.45)


if __name__ == "__main__":
    unittest.main()
