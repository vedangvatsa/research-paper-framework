import unittest

from request_provenance import summarize


class RequestProvenanceTests(unittest.TestCase):
    def test_timezone_order_and_missing_provider_are_preserved(self):
        model = {"id": "fixture", "label": "Synthetic fixture", "service": "openrouter"}
        records = [
            {"model_id": "fixture", "service": "openrouter", "started_at": "2026-01-02T01:00:00+02:00", "request": {"provider": {"only": ["requested"], "allow_fallbacks": False}}, "response": {"data": {"provider": "Returned label"}}},
            {"model_id": "fixture", "service": "openrouter", "started_at": "2026-01-01T23:30:00+00:00", "request": {"provider": {"only": ["requested"], "allow_fallbacks": False}}, "response": {"status": 429, "data": {"error": "synthetic rate limit"}}},
        ]
        result = summarize(model, records, 1)
        self.assertEqual(result["request_records"], 2)
        self.assertEqual(result["provider_field_missing"], 1)
        self.assertEqual(result["returned_provider_counts"], '{"Returned label": 1}')
        self.assertEqual(result["first_request_utc"], "2026-01-01T23:00:00.000000Z")
        self.assertEqual(result["last_request_utc"], "2026-01-01T23:30:00.000000Z")

    def test_changed_routing_is_not_described_as_fixed(self):
        model = {"id": "fixture", "label": "Synthetic fixture", "service": "openrouter"}
        records = [{"model_id": "fixture", "service": "openrouter", "started_at": "2026-01-01T00:00:00Z", "request": {"provider": {"only": [provider]}}} for provider in ("a", "b")]
        with self.assertRaises(AssertionError):
            summarize(model, records, 2)

    def test_direct_api_does_not_invent_a_provider_label(self):
        model = {"id": "fixture", "label": "Synthetic fixture", "service": "cohere"}
        result = summarize(model, [{"config": {"id": "fixture"}, "service": "cohere", "started_at": "2026-01-01T00:00:00Z", "request": {}, "response": {"status": 200, "data": {}}}], 1)
        self.assertEqual(result["provider_constraints"], "null")
        self.assertEqual(result["returned_provider_counts"], "{}")
        self.assertEqual(result["provider_field_missing"], 1)


if __name__ == "__main__":
    unittest.main()
