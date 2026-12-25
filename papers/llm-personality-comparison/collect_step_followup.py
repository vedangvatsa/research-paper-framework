#!/usr/bin/env python3
"""Setup-only output-cap repair for Step 3.7 Flash, before any main response."""

import fcntl
import hashlib
import json

from api_support import ROOT, now, request, write_json
from frontier_access import activate
import modern_io as io
import collect_modern as collector

DATA = ROOT / "data/step_followup"


def load(path):
    return json.loads(path.read_text())


def main():
    activate()
    DATA.mkdir(parents=True, exist_ok=True)
    with (DATA / "collection.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        path = DATA / "candidates.json"
        if path.exists():
            plan = load(path)
        else:
            original = load(ROOT / "data/frontier/candidates.json")
            model = dict(next(m for m in original["models"] if m["id"] == "m55"))
            model["max_output_tokens"] = 4096
            old_runs = list((ROOT / "data/frontier/runs").glob("main-m55-*.json"))
            assert not old_runs, "Cannot repair settings after main outcomes"
            account = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
            assert account["status"] == 200
            prior = io.total() + sum(load(p).get("budget_usd", load(p)["reserved_usd"]) for p in (ROOT / "data/frontier/attempts").glob("*.json"))
            plan = {"prepared_at": now(), "frozen_at": now(), "models": [model], "main_attempts_per_model": 3,
                    "prompt": original["prompt"], "prior_global_conservative_usd": prior,
                    "replacement_key_initial_usage_usd": account["data"]["data"]["usage"],
                    "basis": "The 1536-token setup was truncated. Increase only the setup output cap to 4096 before any main observation for this model; preserve the failed setup and all previous results.",
                    "hashes": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in
                               ("collect_step_followup.py", "modern_io.py", "collect_modern.py", "scoring.py", "validated_recovery.py", "data/instrument.json")}}
            write_json(path, plan)
        io.DATA, collector.DATA = DATA, DATA
        io.BASELINE_USD = plan["prior_global_conservative_usd"]
        io.OPENROUTER_BASELINE_USD = plan["replacement_key_initial_usage_usd"]
        for name, digest in plan["hashes"].items():
            assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
        model = plan["models"][0]
        setup = collector.run_unit(model, plan["prompt"], "setup", 0)
        attempt = load(DATA / "attempts" / (setup["terminal_unit"] + ".json"))
        reserve = io.envelope(model, plan["prompt"])
        forecast = max(io.total() + 3 * 1.2 * attempt["budget_usd"], io.total() + 2 * 1.2 * attempt["budget_usd"] + reserve)
        admitted = setup["validation"]["status"] == "valid" and forecast <= .98
        schedule = []
        if admitted:
            for repetition in range(1, 4):
                row = collector.run_unit(model, plan["prompt"], "main", repetition)
                schedule.append({"unit": row["unit"], "model_id": model["id"], "repetition": repetition})
        write_json(DATA / "frozen_manifest.json", {**plan, "models": [model] if admitted else [], "schedule": schedule,
                   "setup_status": setup["validation"]["status"], "budget_forecast_usd": forecast})
        write_json(DATA / "summary.json", {"main_configurations": int(admitted), "main_attempts": len(schedule),
                   "cumulative_conservative_ledger_usd": io.total(), "setup_status": setup["validation"]["status"]})
        print(load(DATA / "summary.json"))


if __name__ == "__main__":
    main()
