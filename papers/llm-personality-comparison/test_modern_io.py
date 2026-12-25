import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from api_support import write_json
import modern_io as io


class ModernIOTests(unittest.TestCase):
    def config(self):
        return {"service": "openai", "model": "fixture", "label": "fixture", "reasoning_effort": "none",
                "max_output_tokens": 1000, "rates": {"input": .000001, "output": .000002}}

    def test_google_thoughts_are_billed_once(self):
        response = {"status": 200, "data": {"candidates": [{"finishReason": "STOP", "content": {"parts": [{"text": "answer"}]}}],
                    "usageMetadata": {"promptTokenCount": 600, "candidatesTokenCount": 300, "thoughtsTokenCount": 600, "totalTokenCount": 1500}}}
        result = io.normalized_response(response, "gemini")
        self.assertEqual((result["input_tokens"], result["output_tokens"], result["text"]), (600, 900, "answer"))

    def test_openai_incomplete_is_not_a_full_answer(self):
        response = {"status": 200, "data": {"status": "incomplete", "output": [], "usage": {"input_tokens": 50, "output_tokens": 100}}}
        self.assertEqual(io.normalized_response(response, "openai")["finish"], "length")

    def test_only_final_answer_phase_is_scored(self):
        response = {"status": 200, "data": {"status": "completed", "output": [
            {"type": "message", "phase": "commentary", "content": [{"type": "output_text", "text": "Intermediate text"}]},
            {"type": "message", "phase": "final_answer", "content": [{"type": "output_text", "text": "{\"ratings\":{}}"}]},
        ], "usage": {"input_tokens": 10, "output_tokens": 100}}}
        result = io.normalized_response(response, "openai")
        self.assertEqual(result["text"], '{"ratings":{}}')
        self.assertEqual(result["output_tokens"], 100)

    def test_budget_stops_before_network(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            write_json(folder / "attempts/prior.json", {"unit": "prior", "reserved_usd": .753, "service": "openai"})
            with patch.object(io, "DATA", folder), patch.object(io, "request") as network:
                with self.assertRaises(RuntimeError):
                    io.paid_call("new", self.config(), "fixture", "test")
                network.assert_not_called()

    def test_completed_request_is_not_replayed(self):
        config = self.config()
        payload = io.build_payload(config, "fixture")
        import hashlib, json
        row = {"unit": "existing", "request_sha256": hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest(), "reserved_usd": .001}
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            write_json(folder / "attempts/existing.json", row)
            with patch.object(io, "DATA", folder), patch.object(io, "request") as network:
                self.assertEqual(io.paid_call("existing", config, "fixture", "test"), row)
                network.assert_not_called()

    def test_invalid_price_is_rejected(self):
        config = self.config()
        config["rates"]["input"] = float("nan")
        with self.assertRaises(ValueError):
            io.envelope(config, "fixture")

    def test_only_explicit_zero_quota_denials_release_reservations(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            row = {"unit": "denied", "service": "gemini", "reserved_usd": .1, "response": {"status": 429, "data": {
                "error": {"status": "RESOURCE_EXHAUSTED", "message": "generate_content_free_tier_requests, limit: 0"}}}}
            write_json(folder / "attempts/denied.json", row)
            write_json(folder / "attempts/timeout.json", {"unit": "timeout", "service": "gemini", "reserved_usd": .1})
            with patch.object(io, "DATA", folder):
                self.assertEqual(len(io.reconcile_zero_quota_denials()), 1)
                self.assertAlmostEqual(io.total(), io.BASELINE_USD + .1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
