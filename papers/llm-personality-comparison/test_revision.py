"""Tests for cumulative/concurrent reservations and non-replay in the extension."""

import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from api_support import write_json
from collect_revision import Ledger, run_unit
from prepare_study import digest


class RevisionTests(unittest.TestCase):
    def setUp(self):
        self.model = {"id": "fixture", "model": "fixture", "service": "openrouter", "provider_tag": "fixture",
                      "payload": {"messages": [{"role": "user", "content": "fixture"}], "max_tokens": 100},
                      "price_per_token": {"prompt": .00001, "completion": .00001}}
        self.config = {"original_budget_accounted_usd": .46, "operating_cap_usd": .48,
                       "minimum_launch_interval_seconds": 0}

    def test_concurrent_pending_reservations_include_original_spend(self):
        with tempfile.TemporaryDirectory() as directory:
            ledger = Ledger(self.config, Path(directory))
            def attempt(index):
                try:
                    ledger.reserve(self.model, f"fixture-{index}", "test", index, check_remote=False)
                    return True
                except RuntimeError:
                    return False
            with ThreadPoolExecutor(max_workers=8) as pool:
                results = list(pool.map(attempt, range(20)))
            self.assertEqual(sum(results), 3)
            self.assertLessEqual(ledger.total(), .48)
            self.assertGreater(ledger.total(), .46)

    def test_completed_attempt_releases_only_its_own_envelope(self):
        with tempfile.TemporaryDirectory() as directory:
            ledger = Ledger(self.config, Path(directory))
            a = ledger.reserve(self.model, "a", "test", 0, check_remote=False)
            b = ledger.reserve(self.model, "b", "test", 0, check_remote=False)
            a["budget_usd"] = .001
            ledger.finish(a)
            self.assertAlmostEqual(ledger.total(), .46 + .001 + b["reserved_usd"])

    def test_existing_unit_does_not_send_again(self):
        with tempfile.TemporaryDirectory() as directory:
            ledger = Ledger(self.config, Path(directory))
            record = {"request_sha256": digest(self.model["payload"])}
            write_json(Path(directory) / "runs/main-fixture-01.json", record)
            with patch("collect_revision.request") as network:
                self.assertEqual(run_unit(ledger, self.model, "main", 1), record)
                network.assert_not_called()

    def test_interrupted_reservation_is_not_replayed(self):
        with tempfile.TemporaryDirectory() as directory:
            ledger = Ledger(self.config, Path(directory))
            ledger.reserve(self.model, "main-fixture-01", "main", 1, check_remote=False)
            before = ledger.total()
            with patch("collect_revision.request") as network:
                result = run_unit(ledger, self.model, "main", 1)
                self.assertEqual(result["validation"]["status"], "interrupted_unknown")
                self.assertEqual(ledger.total(), before)
                network.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
