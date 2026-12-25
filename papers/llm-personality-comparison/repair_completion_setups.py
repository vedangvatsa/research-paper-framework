#!/usr/bin/env python3
"""One documented pre-main provider repair for two failed pilot setups."""

import copy
import fcntl
import hashlib
from decimal import Decimal

from api_support import ROOT, now, write_json
from collect_completion_pilot import run_unit, schedule, verify_prepared
from completion_io import DATA, envelope, load, spent
from frontier_access import activate


def main():
    activate()
    with (DATA / "collection.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        assert not list((DATA / "runs").glob("main-*.json")), "Setup repair cannot follow main observations"
        prepared = load(DATA / "candidates.json")
        verify_prepared(prepared)
        marker = DATA / "provider_repair_plan.json"
        if not marker.exists():
            write_json(DATA / "manifest_before_provider_repair.json", load(DATA / "frozen_manifest.json"))
            write_json(DATA / "admissions_before_provider_repair.json", load(DATA / "admissions.json"))
            write_json(marker, {"frozen_at": now(), "repairs": [{"model_id": "m55", "provider": "novita/fp8", "json_mode": False},
                                                                 {"model_id": "m24", "provider": "deepinfra/bf16", "json_mode": True}],
                                "hashes": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in ("completion_setup_amendment.md", "repair_completion_setups.py")}})
        plan = load(marker)
        for name, digest in plan["hashes"].items():
            assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
        decisions = load(DATA / "admissions.json")
        folder = ROOT / load(ROOT / "planning/completion_followup/latest_access.json")["directory"]
        operating = Decimal(load(DATA / "authorization.json")["operating_additional_cap_usd"])
        for repair in plan["repairs"]:
            mid = repair["model_id"]
            if decisions[mid].get("provider_repair_completed"):
                continue
            config = copy.deepcopy(next(m for m in prepared["models"] if m["id"] == mid))
            endpoints = load(folder / (mid + "_endpoints.json"))["data"]["data"]["endpoints"]
            endpoint = next(e for e in endpoints if e["tag"] == repair["provider"] and e["status"] == 0)
            config.update({"provider_tag": endpoint["tag"], "endpoint_snapshot": endpoint, "json_mode": repair["json_mode"],
                           "rates": {"input": float(endpoint["pricing"]["prompt"]), "output": float(endpoint["pricing"]["completion"])}})
            unit = f'setup-repair-{mid}-A-{config["max_output_tokens"]}'
            run = run_unit(unit, config, prepared["prompts"]["A"], "setup", "A", 0)
            if mid == "m55" and run["validation"]["status"] == "truncated":
                config = {**config, "max_output_tokens": 32768}
                if spent() + envelope(config, prepared["prompts"]["A"]) <= operating:
                    run = run_unit("setup-repair-m55-A-32768", config, prepared["prompts"]["A"], "setup", "A", 0)
            decisions[mid] = {"at": now(), "admitted": run["validation"]["status"] == "valid", "status": run["validation"]["status"],
                              "setup_unit": run["unit"], "config": config, "provider_repair_completed": True,
                              "basis": "Pre-main supported-provider repair; interpretable maps may contain null; no score-based admission"}
            write_json(DATA / "admissions.json", decisions)
        def main_bound():
            return sum((3 * envelope(r["config"], text) for r in decisions.values() if r["admitted"] for text in prepared["prompts"].values()), Decimal(0))
        if spent() + main_bound() > operating and decisions["m47"]["admitted"] and not decisions["m47"].get("budget_cap_repair"):
            previous_run = load(DATA / "runs" / (decisions["m47"]["setup_unit"] + ".json"))
            previous = load(DATA / "attempts" / (previous_run["terminal_unit"] + ".json"))
            if previous["answer"]["output_tokens"] < 2048:
                config = {**decisions["m47"]["config"], "max_output_tokens": 3072}
                run = run_unit("setup-budget-m47-A-3072", config, prepared["prompts"]["A"], "setup", "A", 0)
                assert run["validation"]["status"] == "valid", "Reduced pre-main cap failed; do not start main collection"
                decisions["m47"] = {"at": now(), "admitted": True, "status": "valid", "setup_unit": run["unit"], "config": config, "budget_cap_repair": True}
                write_json(DATA / "admissions.json", decisions)
        assert spent() + main_bound() <= operating, "Full main schedule no longer fits; no main requests sent"
        admitted = [decisions[m["id"]]["config"] for m in prepared["models"] if decisions[m["id"]]["admitted"]]
        write_json(DATA / "frozen_manifest.json", {**prepared, "frozen_at": now(), "models": admitted, "admissions": decisions,
                   "schedule": schedule(admitted, prepared["schedule_seed"], prepared["repetitions"]),
                   "actual_setup_ledger_usd": str(spent()), "full_main_envelopes_usd": str(main_bound()),
                   "setup_repair_plan": "provider_repair_plan.json", "repair_hashes": plan["hashes"]})
        print({"admitted": [(m["id"], m["max_output_tokens"], m["provider_tag"]) for m in admitted],
               "setup_ledger_usd": str(spent()), "full_main_envelopes_usd": str(main_bound())})


if __name__ == "__main__":
    main()
