import json
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

import completion_io as io
from api_support import write_json
from collect_completion_pilot import schedule
from completion_prompts import prompts


class CompletionPilotTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.folder = Path(self.temporary.name)
        self.data_patch = patch.object(io, "DATA", self.folder)
        self.data_patch.start()
        self.config = {"id": "fixture", "model": "fixture/model", "provider_tag": "fixture", "max_output_tokens": 100,
                       "rates": {"input": .000001, "output": .000002}, "json_mode": True}
        write_json(self.folder / "authorization.json", {"additional_cap_usd": "1", "operating_additional_cap_usd": ".98", "prior_conservative_usd": ".94232365461"})

    def tearDown(self):
        self.data_patch.stop()
        self.temporary.cleanup()

    def test_budget_stop_occurs_before_any_network(self):
        write_json(self.folder / "attempts/previous.json", {"reserved_usd": ".9799"})
        with patch.object(io, "request") as network:
            with self.assertRaises(RuntimeError):
                io.paid_call("test", self.config, "x", "main", "A")
            network.assert_not_called()

    def test_key_limit_is_an_independent_gate(self):
        with patch.object(io, "request", return_value={"status": 200, "data": {"data": {"limit_remaining": .000001}}}) as network:
            with self.assertRaises(RuntimeError):
                io.paid_call("test", self.config, "x", "main", "A")
            self.assertEqual(network.call_count, 1)
            self.assertIn("/key", network.call_args.args[0])

    def test_interrupted_reservation_is_not_replayed(self):
        import hashlib
        body = io.payload(self.config, "x")
        digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
        write_json(self.folder / "attempts/test.json", {"request_sha256": digest, "condition": "A", "reserved_usd": ".02"})
        with patch.object(io, "request") as network:
            result = io.paid_call("test", self.config, "x", "main", "A")
            network.assert_not_called()
            self.assertNotIn("response", result)
        self.assertEqual(io.spent(), Decimal(".02"))

    def test_success_reconciles_receipt_and_is_resumable(self):
        responses = [{"status": 200, "data": {"data": {"limit_remaining": 1}}},
                     {"status": 200, "data": {"choices": [{"message": {"content": "{}"}, "finish_reason": "stop"}], "usage": {"prompt_tokens": 1, "completion_tokens": 1, "cost": .000003}}}]
        with patch.object(io, "request", side_effect=responses) as network:
            first = io.paid_call("test", self.config, "x", "main", "A")
            second = io.paid_call("test", self.config, "x", "main", "A")
            self.assertEqual(network.call_count, 2)
            self.assertEqual(first, second)
        self.assertEqual(io.spent(), Decimal(".000003"))

    def test_mandatory_reasoning_cannot_be_disabled(self):
        with self.assertRaises(ValueError):
            io.payload({**self.config, "mandatory_reasoning": True, "reasoning_request": {"enabled": False}}, "x")

    def test_unfunded_retry_keeps_the_sent_attempt_as_terminal(self):
        import collect_completion_pilot as collector
        failed = {"response": {"status": 429, "data": {"error": {"message": "Fixture limit"}}}}
        with patch.object(collector, "DATA", self.folder), patch.object(collector, "paid_call", side_effect=[failed, io.PreSendStop("Fixture budget gate")]), patch.object(collector.time, "sleep"):
            result = collector.run_unit("fixture", self.config, "x", "main", "A", 1)
        self.assertEqual(result["attempt_units"], ["fixture-a1"])
        self.assertEqual(result["terminal_unit"], "fixture-a1")
        self.assertEqual(result["validation"]["status"], "http_error")
        self.assertIn("unsent_retry_reason", result)

    def test_conditions_preserve_all_items_and_original_control(self):
        from api_support import ROOT
        original = json.loads((ROOT / "data/modern/frozen_manifest.json").read_text())["prompt"]
        texts = prompts()
        self.assertEqual(texts["A"], original)
        self.assertTrue(all(p.splitlines()[-50:] == original.splitlines()[-50:] for p in texts.values()))
        self.assertIn("do not select null in this condition", texts["C"])
        self.assertIn("use null for that item", texts["B"])

    def test_schedule_has_every_model_condition_repeat_once(self):
        entries = schedule([{"id": "a"}, {"id": "b"}], 20261009, 3)
        self.assertEqual(len(entries), 18)
        self.assertEqual({(e["model_id"], e["condition"], e["repetition"]) for e in entries}, {(m, c, r) for m in ("a", "b") for c in "ABC" for r in (1, 2, 3)})
        self.assertEqual(entries, schedule([{"id": "a"}, {"id": "b"}], 20261009, 3))


if __name__ == "__main__":
    unittest.main()
