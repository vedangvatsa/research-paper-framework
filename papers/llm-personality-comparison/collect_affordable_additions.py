#!/usr/bin/env python3
"""Final two prominent products, admitted only if full-call envelopes fit."""

import fcntl
import hashlib
import json

from api_support import ROOT, now, request, write_json
from frontier_access import activate
import modern_io as io
import collect_modern as collector

DATA = ROOT / "data/affordable_additions"
SPECS = [("m57", "Mistral Large 4", "Mistral", "mistralai/mistral-large-4-0"),
         ("m58", "Llama 4 Maverick", "Meta", "meta-llama/llama-4-maverick")]


def load(path):
    return json.loads(path.read_text())


def main():
    activate()
    DATA.mkdir(parents=True, exist_ok=True)
    with (DATA / "collection.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if (DATA / "candidates.json").exists():
            plan = load(DATA / "candidates.json")
        else:
            prior = io.total()
            for directory in ("frontier", "step_followup", "step_8192"):
                for path in (ROOT / "data" / directory / "attempts").glob("*.json"):
                    row = load(path)
                    prior += row.get("budget_usd", row["reserved_usd"])
            prompt = load(ROOT / "data/modern/frozen_manifest.json")["prompt"]
            catalog = {m["id"]: m for m in load(ROOT / "planning/overall/public_catalog.json")["data"]}
            models = []
            for mid, label, developer, api_id in SPECS:
                endpoints = request("https://openrouter.ai/api/v1/models/" + api_id + "/endpoints")
                assert endpoints["status"] == 200
                usable = [e for e in endpoints["data"]["data"]["endpoints"] if e.get("status") == 0 and "max_tokens" in e["supported_parameters"]
                          and not any(t in e["tag"] for t in ("/priority", "/fast", "/ultrafast"))]
                endpoint = min(usable, key=lambda e: 900 * float(e["pricing"]["prompt"]) + 600 * float(e["pricing"]["completion"]))
                model = {"id": mid, "label": label, "developer": developer, "service": "openrouter", "model": api_id,
                         "provider_tag": endpoint["tag"], "max_output_tokens": 1536, "json_mode": "response_format" in endpoint["supported_parameters"],
                         "rates": {"input": float(endpoint["pricing"]["prompt"]), "output": float(endpoint["pricing"]["completion"])},
                         "endpoint_snapshot": endpoint, "catalog_metadata": catalog[api_id], "price_source": "Fresh endpoint catalog"}
                if "reasoning_effort" in endpoint["supported_parameters"]:
                    efforts = catalog[api_id].get("reasoning", {}).get("supported_efforts", [])
                    if "none" in efforts:
                        model["reasoning_request"] = {"effort": "none", "exclude": True}
                    elif "low" in efforts:
                        model["reasoning_request"] = {"effort": "low", "exclude": True}
                models.append(model)
            worst = sum(4 * io.envelope(model, prompt) for model in models)
            assert prior + worst <= .98, "Do not launch additions without room for all successful-call envelopes"
            account = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
            assert account["status"] == 200
            plan = {"prepared_at": now(), "frozen_at": now(), "models": models, "prompt": prompt, "main_attempts_per_model": 3,
                    "prior_global_conservative_usd": prior, "reserved_plan_bound_usd": worst,
                    "replacement_key_initial_usage_usd": account["data"]["data"]["usage"],
                    "basis": "Mistral Large 4 and Llama 4 Maverick add prominent missing product versions; all four successful-call envelopes per model fit before inference. No further additions after this plan.",
                    "hashes": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in
                               ("collect_affordable_additions.py", "modern_io.py", "collect_modern.py", "scoring.py", "validated_recovery.py", "data/instrument.json")}}
            write_json(DATA / "candidates.json", plan)
        io.DATA, collector.DATA = DATA, DATA
        io.BASELINE_USD = plan["prior_global_conservative_usd"]
        io.OPENROUTER_BASELINE_USD = plan["replacement_key_initial_usage_usd"]
        for name, digest in plan["hashes"].items():
            assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
        models, schedule, exclusions = [], [], []
        for model in plan["models"]:
            setup = collector.run_unit(model, plan["prompt"], "setup", 0)
            if setup["validation"]["status"] != "valid":
                exclusions.append({"id": model["id"], "reason": "Setup was not a complete interpretable map"})
                continue
            models.append(model)
            for repetition in range(1, 4):
                row = collector.run_unit(model, plan["prompt"], "main", repetition)
                schedule.append({"unit": row["unit"], "model_id": model["id"], "repetition": repetition})
        write_json(DATA / "frozen_manifest.json", {**plan, "models": models, "schedule": schedule, "setup_excluded": exclusions})
        result = {"main_configurations": len(models), "main_attempts": len(schedule), "cumulative_conservative_ledger_usd": io.total()}
        write_json(DATA / "summary.json", result)
        print(result)


if __name__ == "__main__":
    main()
