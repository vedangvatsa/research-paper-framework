#!/usr/bin/env python3
"""Snapshot a current-model candidate panel and estimate cost without inference."""

from datetime import datetime, timezone

from api_support import ROOT, now, request, write_json

IDS = [
    "openai/gpt-6-astra",
    "openai/gpt-6-luna",
    "openai/gpt-6.1-sol",
    "anthropic/claude-sonnet-5.5",
    "anthropic/claude-opus-5.5",
    "google/gemini-3.8-flash",
    "z-ai/glm-5.3-prime",
    "deepseek/deepseek-v4.1-flash",
    "qwen/qwen3.8-max-prime",
    "moonshotai/kimi-k3",
    "x-ai/grok-4.7",
    "minimax/minimax-m3",
]


def main():
    response = request("https://openrouter.ai/api/v1/models")
    assert response["status"] == 200
    catalog = {m["id"]: m for m in response["data"]["data"]}
    rows = []
    for identifier in IDS:
        model = catalog[identifier]
        rates = {key: float(model["pricing"][key]) for key in ("prompt", "completion")}
        rows.append({"id": identifier, "name": model["name"],
                     "catalog_added_date": datetime.fromtimestamp(model["created"], timezone.utc).date().isoformat(),
                     "pricing": model["pricing"], "supported_parameters": model.get("supported_parameters", []),
                     "answer_only_cost_11_calls_usd": 11 * (650 * rates["prompt"] + 400 * rates["completion"])})
    response = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
    assert response["status"] == 200
    key = response["data"]["data"]
    record = {"checked_at": now(), "status": "candidate_plan_no_inference",
              "main_attempts_per_model_proposed": 10, "setup_attempts_per_model_proposed": 1,
              "cost_assumptions": {"input_tokens_per_call": 650, "visible_answer_tokens_per_call": 400,
                                   "extra_reasoning_tokens": "not included", "retries": "not included",
                                   "cache_discounts": "not included", "rates": "public catalog headline rates"},
              "answer_only_estimate_usd": sum(row["answer_only_cost_11_calls_usd"] for row in rows),
              "account": {field: key[field] for field in ("usage", "limit", "limit_remaining")},
              "candidates": rows}
    write_json(ROOT / "planning/modern_model_catalog.json", record)
    print("Current candidates (not yet assessed):")
    for row in rows:
        print(row["name"], "|", row["id"])
    print(f'Answer-only estimate, 10 main + 1 setup each: ${record["answer_only_estimate_usd"]:.4f}')
    print(f'Current remaining key allowance: ${key["limit_remaining"]:.4f}')


if __name__ == "__main__":
    main()
