#!/usr/bin/env python3
"""A separate, bounded follow-up using the authorized replacement key."""

import fcntl
import hashlib
import json

from api_support import ROOT, now, request, write_json
from frontier_access import activate
import modern_io as io
import collect_modern as collector

DATA = ROOT / "data/frontier"
SPECS = [("m53", "Claude Opus 5.5", "Anthropic", "anthropic/claude-opus-5.5"),
         ("m54", "MiMo-V2.6-Pro", "Xiaomi", "xiaomi/mimo-v2.6-pro"),
         ("m55", "Step 3.7 Flash", "StepFun", "stepfun/step-3.7-flash"),
         ("m56", "Kimi K3", "Moonshot", "moonshotai/kimi-k3")]


def load(path):
    return json.loads(path.read_text())


def prepare():
    if (DATA / "candidates.json").exists():
        return load(DATA / "candidates.json")
    source = load(ROOT / "planning/overall/missing_frontier_candidates.json")
    lookup = {row["model"]: row for row in source}
    account = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
    if account["status"] != 200:
        raise RuntimeError("Replacement credential does not authenticate; no inference sent")
    key = account["data"]["data"]
    configs = []
    for mid, label, developer, model_id in SPECS:
        row = lookup[model_id]
        usable = [e for e in row["endpoints"] if not any(tag in e["tag"] for tag in ("/priority", "/fast", "/ultrafast"))]
        endpoint = next((e for e in usable if developer == "Anthropic" and e["tag"] == "anthropic"), usable[0])
        config = {"id": mid, "label": label, "developer": developer, "service": "openrouter", "model": model_id,
                  "provider_tag": endpoint["tag"], "max_output_tokens": 1536,
                  "rates": {"input": float(endpoint["pricing"]["prompt"]), "output": float(endpoint["pricing"]["completion"])},
                  "json_mode": "response_format" in endpoint["supported_parameters"], "endpoint_snapshot": endpoint,
                  "price_source": "Fresh public endpoint catalog retained in planning/overall"}
        if "reasoning_effort" in endpoint["supported_parameters"]:
            config["reasoning_request"] = {"effort": "low", "exclude": True}
        elif "reasoning" in endpoint["supported_parameters"] and not row["catalog"].get("reasoning", {}).get("mandatory"):
            config["reasoning_request"] = {"enabled": False, "exclude": True}
        configs.append(config)
    record = {"prepared_at": now(), "frozen_at": now(), "models": configs, "main_attempts_per_model": 3,
              "prompt": load(ROOT / "data/modern/frozen_manifest.json")["prompt"],
              "prior_global_conservative_usd": io.total(), "replacement_key_initial_usage_usd": key["usage"],
              "replacement_key_limit_usd": key.get("limit"), "authorization_usd": 1, "operating_cap_usd": .98,
              "admission_rule": "Complete setup map, projected main costs with 20% margin, and final-call envelope fit",
              "hashes": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in
                         ("frontier_protocol.md", "collect_frontier.py", "frontier_access.py", "modern_io.py", "collect_modern.py", "scoring.py", "validated_recovery.py", "data/instrument.json")}}
    write_json(DATA / "candidates.json", record)
    (DATA / "protocol_at_freeze.md").write_text((ROOT / "frontier_protocol.md").read_text())
    return record


def main():
    activate()
    DATA.mkdir(parents=True, exist_ok=True)
    with (DATA / "collection.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        config = prepare()
        for name, digest in config["hashes"].items():
            path = DATA / "protocol_at_freeze.md" if name == "frontier_protocol.md" else ROOT / name
            assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
        io.DATA = DATA
        io.BASELINE_USD = config["prior_global_conservative_usd"]
        io.OPENROUTER_BASELINE_USD = config["replacement_key_initial_usage_usd"]
        collector.DATA = DATA
        decisions_path = DATA / "admissions.json"
        decisions = load(decisions_path) if decisions_path.exists() else {}
        admitted, schedule = [], []
        for model in config["models"]:
            mid = model["id"]
            if mid not in decisions:
                try:
                    setup = collector.run_unit(model, config["prompt"], "setup", 0)
                except RuntimeError as exc:
                    decisions[mid] = {"at": now(), "admitted": False, "reason": str(exc), "setup_completed": False}
                    write_json(decisions_path, decisions)
                    continue
                terminal = load(DATA / "attempts" / (setup["terminal_unit"] + ".json"))
                cost = terminal["budget_usd"]
                reserve = io.envelope(model, config["prompt"])
                expected_end = io.total() + 3 * 1.2 * cost
                last_request_bound = io.total() + 2 * 1.2 * cost + reserve
                complete = setup["validation"]["status"] == "valid"
                allow = complete and max(expected_end, last_request_bound) <= io.OPERATING_CAP_USD
                decisions[mid] = {"at": now(), "admitted": allow, "setup_completed": True, "setup_unit": setup["unit"],
                                  "setup_status": setup["validation"]["status"], "setup_valuation_usd": cost,
                                  "forecast_end_usd": expected_end, "last_request_bound_usd": last_request_bound,
                                  "reason": "Setup and budget forecast passed" if allow else "Setup completeness or budget forecast failed"}
                write_json(decisions_path, decisions)
            if not decisions[mid]["admitted"]:
                continue
            actual = []
            for repetition in range(1, 4):
                unit = f"main-{mid}-{repetition:02}"
                try:
                    run = collector.run_unit(model, config["prompt"], "main", repetition)
                except RuntimeError as exc:
                    # A pre-send budget rejection is not an observed questionnaire.
                    attempts = sorted((DATA / "attempts").glob(unit + "-a*.json"))
                    if attempts:
                        terminal = load(attempts[-1])
                        run = {"unit": unit, "model_id": mid, "phase": "main", "repetition": repetition,
                               "attempt_units": [p.stem for p in attempts], "terminal_unit": terminal["unit"],
                               "validation": {"status": "http_error" if terminal.get("response") else "interrupted_unknown", "ratings": None}}
                        write_json(DATA / "runs" / (unit + ".json"), run)
                    else:
                        decisions[mid]["unsent_budget_stop"] = str(exc)
                        write_json(decisions_path, decisions)
                        break
                actual.append({"unit": unit, "model_id": mid, "repetition": repetition})
            if actual:
                admitted.append(model)
                schedule.extend(actual)
            write_json(DATA / "frozen_manifest.json", {**config, "models": admitted, "schedule": schedule,
                       "roster_semantics": "Predeclared settings; admission before each model's main runs, using fixed cost/availability rule", "admissions": decisions})
        write_json(DATA / "frozen_manifest.json", {**config, "models": admitted, "schedule": schedule, "admissions": decisions})
        report = {"completed_at": now(), "main_configurations": len(admitted), "actual_main_attempts": len(schedule),
                  "cumulative_conservative_ledger_usd": io.total(), "admissions": decisions}
        write_json(DATA / "summary.json", report)
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
