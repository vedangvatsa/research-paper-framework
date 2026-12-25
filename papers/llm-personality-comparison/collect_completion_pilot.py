#!/usr/bin/env python3
"""Fixed-budget technical setup and balanced three-condition pilot collection."""

import argparse
import copy
import fcntl
import hashlib
import json
import random
import time
from decimal import Decimal

from api_support import ROOT, now, write_json
from completion_io import DATA, PreSendStop, envelope, load, paid_call, spent
from frontier_access import activate
from validated_recovery import recover


def verify_prepared(prepared):
    for name, digest in prepared["hashes"].items():
        path = DATA / "protocol_at_prepare.md" if name == "completion_protocol.md" else ROOT / name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, "Prepared source changed: " + name


def run_unit(unit, config, prompt, phase, condition, repetition):
    destination = DATA / "runs" / (unit + ".json")
    if destination.exists():
        return load(destination)
    attempts = []
    retry_blocked = None
    for number in (1, 2):
        attempt_unit = f"{unit}-a{number}"
        try:
            record = paid_call(attempt_unit, config, prompt, phase, condition)
        except PreSendStop as exc:
            if not attempts:
                raise
            retry_blocked = str(exc)
            break
        attempts.append(attempt_unit)
        response = record.get("response")
        if response is None:
            validation = {"status": "interrupted_unknown", "ratings": None}
            break
        status = response["status"]
        if status == 200 and not response.get("data", {}).get("error"):
            validation = recover(record["answer"]["text"], record["answer"]["finish"])
            break
        validation = {"status": "http_error", "ratings": None}
        if number == 1 and (status == 429 or 500 <= status < 600):
            time.sleep(2)
            continue
        break
    result = {"unit": unit, "model_id": config["id"], "phase": phase, "condition": condition,
              "repetition": repetition, "attempt_units": attempts, "terminal_unit": attempts[-1],
              "completed_at": now(), "validation": validation}
    if retry_blocked:
        result["unsent_retry_reason"] = retry_blocked
    write_json(destination, result)
    return result


def schedule(models, seed, repetitions):
    rng = random.Random(seed)
    entries = []
    for repetition in range(1, repetitions + 1):
        block = list(models)
        rng.shuffle(block)
        for model in block:
            conditions = list("ABC")
            rng.shuffle(conditions)
            for condition in conditions:
                entries.append({"unit": f'main-{model["id"]}-{condition}-{repetition:02}', "model_id": model["id"],
                                "condition": condition, "repetition": repetition})
    return entries


def setup(prepared, limit):
    decisions_path = DATA / "admissions.json"
    decisions = load(decisions_path) if decisions_path.exists() else {}
    processed = 0
    operating = Decimal(load(DATA / "authorization.json")["operating_additional_cap_usd"])
    for initial in prepared["models"]:
        mid = initial["id"]
        if mid in decisions:
            continue
        config = copy.deepcopy(initial)
        unit = f'setup-{mid}-A-{config["max_output_tokens"]}'
        run = run_unit(unit, config, prepared["prompts"]["A"], "setup", "A", 0)
        if run["validation"]["status"] == "truncated":
            for cap in prepared["repair_rules"][mid]:
                repaired = {**config, "max_output_tokens": cap}
                # Budget-gate the repair plus one complete nine-slot model block.
                bound = spent() + envelope(repaired, prepared["prompts"]["A"]) + sum((3 * envelope(repaired, p) for p in prepared["prompts"].values()), Decimal(0))
                if bound > operating:
                    break
                config = repaired
                unit = f'setup-{mid}-A-{cap}'
                run = run_unit(unit, config, prepared["prompts"]["A"], "setup", "A", 0)
                if run["validation"]["status"] != "truncated":
                    break
        decisions[mid] = {"at": now(), "admitted": run["validation"]["status"] == "valid", "setup_unit": run["unit"],
                          "status": run["validation"]["status"], "config": config,
                          "basis": "An interpretable complete item map, including nulls, establishes technical feasibility; trait values and numeric-domain completeness do not determine admission"}
        write_json(decisions_path, decisions)
        processed += 1
        if limit and processed >= limit:
            break
    if set(decisions) == {m["id"] for m in prepared["models"]}:
        admitted = [decisions[m["id"]]["config"] for m in prepared["models"] if decisions[m["id"]]["admitted"]]
        main_bound = sum((3 * envelope(m, p) for m in admitted for p in prepared["prompts"].values()), Decimal(0))
        assert spent() + main_bound <= operating, "Setup completed but full main envelopes no longer fit; no main requests will be sent"
        target = DATA / "frozen_manifest.json"
        if not target.exists():
            write_json(target, {**prepared, "frozen_at": now(), "models": admitted, "admissions": decisions,
                               "schedule": schedule(admitted, prepared["schedule_seed"], prepared["repetitions"]),
                               "actual_setup_ledger_usd": str(spent()), "full_main_envelopes_usd": str(main_bound)})
        print(json.dumps({"admissions": {mid: {"admitted": r["admitted"], "status": r["status"], "output_cap": r["config"]["max_output_tokens"]} for mid, r in decisions.items()},
                          "additional_setup_ledger_usd": str(spent()), "full_main_envelopes_usd": str(main_bound)}, indent=2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", required=True, choices=("setup", "main"))
    parser.add_argument("--limit", type=int, default=0, help="Maximum completed model setups or questionnaire units this invocation; zero means all")
    args = parser.parse_args()
    activate()
    prepared = load(DATA / "candidates.json")
    verify_prepared(prepared)
    with (DATA / "collection.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if args.phase == "setup":
            setup(prepared, args.limit)
            return
        manifest = load(DATA / "frozen_manifest.json")
        roster = {m["id"]: m for m in manifest["models"]}
        count = 0
        for entry in manifest["schedule"]:
            if (DATA / "runs" / (entry["unit"] + ".json")).exists():
                continue
            run_unit(entry["unit"], roster[entry["model_id"]], manifest["prompts"][entry["condition"]], "main", entry["condition"], entry["repetition"])
            count += 1
            if args.limit and count >= args.limit:
                break
        complete = sum((DATA / "runs" / (e["unit"] + ".json")).exists() for e in manifest["schedule"])
        print(json.dumps({"main_units_complete": complete, "main_units_planned": len(manifest["schedule"]), "additional_ledger_usd": str(spent())}, indent=2))


if __name__ == "__main__":
    main()
