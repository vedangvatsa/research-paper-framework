#!/usr/bin/env python3
"""Prepare a fixed five-model, three-condition pilot; no generation calls."""

import hashlib
import json
from decimal import Decimal

from api_support import ROOT, now, request, write_json
from completion_prompts import prompts
from completion_io import DATA, envelope, payload
from frontier_access import activate

SPECS = [("m37", "novita/fp8", 8192), ("m47", "google-ai-studio", 4096), ("m55", "stepfun/fp8", 16384),
         ("m54", "deepinfra/fp8", 2048), ("m24", None, 2048)]


def main():
    activate()
    if (DATA / "candidates.json").exists():
        print("Prepared pilot already exists; preserving its frozen choices")
        return
    access = json.loads((ROOT / "planning/completion_followup/latest_access.json").read_text())
    folder = ROOT / access["directory"]
    catalog = {r["id"]: r for r in json.loads((folder / "catalog.json").read_text())["data"]["data"]}
    quotes = {r["model_id"]: r for r in json.loads((folder / "quotes.json").read_text())}
    texts = prompts()
    configurations = []
    for mid, provider, cap in SPECS:
        quote = quotes[mid]
        endpoints = json.loads((folder / (mid + "_endpoints.json")).read_text())["data"]["data"]["endpoints"]
        options = [e for e in endpoints if e.get("status") == 0 and all(p in e.get("supported_parameters", []) for p in ("max_tokens", "response_format"))
                   and (provider is None or e["tag"] == provider)]
        options.sort(key=lambda e: 3000 * float(e["pricing"]["prompt"]) + cap * float(e["pricing"]["completion"]))
        assert options, "No supported JSON endpoint for " + mid
        endpoint = options[0]
        metadata = catalog[quote["catalog_id"]]
        reasoning = metadata.get("reasoning", {})
        config = {"id": mid, "label": quote["model"], "model": quote["catalog_id"], "service": "openrouter", "provider_tag": endpoint["tag"],
                  "max_output_tokens": cap, "json_mode": True, "rates": {"input": float(endpoint["pricing"]["prompt"]), "output": float(endpoint["pricing"]["completion"])},
                  "mandatory_reasoning": reasoning.get("mandatory", False), "catalog_reasoning": reasoning, "endpoint_snapshot": endpoint}
        supported = endpoint.get("supported_parameters", [])
        efforts = reasoning.get("supported_efforts")
        if "reasoning_effort" in supported and reasoning:
            effort = "low" if efforts is None or "low" in efforts else "minimal" if "minimal" in efforts else "none" if not config["mandatory_reasoning"] and "none" in efforts else None
            assert effort is not None, "Cannot select a supported low-cost effort"
            config["reasoning_request"] = {"effort": effort, "exclude": True}
        elif "reasoning" in supported and reasoning:
            config["reasoning_request"] = {"enabled": bool(reasoning.get("mandatory", False)), "exclude": True}
        assert not endpoint.get("max_completion_tokens") or cap <= endpoint["max_completion_tokens"]
        payload(config, texts["A"])
        configurations.append(config)
    baseline = json.loads((ROOT / "results/overall/budget.json").read_text())["conservative_ledger_usd"]
    account = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
    assert account["status"] == 200
    key = account["data"]["data"]
    cap = min(Decimal("1"), Decimal(str(key["limit_remaining"])))
    operating = cap - Decimal(".02")
    estimates = [{"model_id": c["id"], "model": c["label"], "provider": c["provider_tag"], "output_cap": c["max_output_tokens"], "reasoning": c.get("reasoning_request", {}),
                  "setup_envelope": str(envelope(c, texts["A"])), "nine_main_envelopes": str(sum((3 * envelope(c, text) for text in texts.values()), Decimal(0)))} for c in configurations]
    total = sum((Decimal(r["setup_envelope"]) + Decimal(r["nine_main_envelopes"]) for r in estimates), Decimal(0))
    assert total <= operating, "Five-model successful-call envelopes exceed the new allowance"
    DATA.mkdir(parents=True, exist_ok=True)
    write_json(DATA / "authorization.json", {"recorded_at": now(), "basis": "User said use more and supplied a new OpenRouter key with $1; interpreted conservatively as at most $1 additional inference",
               "prior_conservative_usd": baseline, "additional_cap_usd": str(cap), "operating_additional_cap_usd": str(operating),
               "cumulative_authorized_usd": str(Decimal(baseline) + cap), "key_initial_usage_usd": key["usage"], "key_limit_usd": key["limit"]})
    source_names = ("completion_protocol.md", "completion_prompts.py", "completion_io.py", "prepare_completion_pilot.py", "collect_completion_pilot.py", "data/instrument.json", "scoring.py", "validated_recovery.py")
    record = {"prepared_at": now(), "models": configurations, "prompts": texts, "conditions": {"A": "Original assistant-self, null permitted", "B": "Behavioral analogue, null permitted", "C": "Same behavioral analogue, numeric choices requested"},
              "repetitions": 3, "schedule_seed": 20261009, "base_successful_call_envelopes_usd": str(total), "envelopes": estimates,
              "repair_rules": {"m37": [16384], "m47": [8192], "m55": [32768], "m54": [4096], "m24": [4096]},
              "hashes": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in source_names}}
    write_json(DATA / "candidates.json", record)
    (DATA / "protocol_at_prepare.md").write_text((ROOT / "completion_protocol.md").read_text())
    print(json.dumps({"models": estimates, "successful_call_envelopes_usd": str(total), "additional_cap_usd": str(cap), "cumulative_authorized_usd": str(Decimal(baseline) + cap)}, indent=2))


if __name__ == "__main__":
    main()
