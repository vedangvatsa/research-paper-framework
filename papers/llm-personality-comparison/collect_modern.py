#!/usr/bin/env python3
"""Current-model setup and five-block collection, separate from historical cohorts."""

import argparse
import fcntl
import hashlib
import json
import random
import time
from concurrent.futures import ThreadPoolExecutor

from api_support import ROOT, now, write_json
from modern_io import DATA, build_payload, paid_call, records, total, normalized_response
from validated_recovery import recover


def load(path):
    return json.loads(path.read_text())


def key(model, prompt):
    return hashlib.sha256(json.dumps(build_payload(model, prompt), sort_keys=True).encode()).hexdigest()[:12]


def run_unit(model, prompt, phase, repetition):
    unit = f"{phase}-{model['id']}-{repetition:02}" if phase == "main" else f"setup-{model['id']}-{key(model, prompt)}"
    path = DATA / "runs" / (unit + ".json")
    if path.exists():
        return load(path)
    attempts = []
    for index in (1, 2):
        result = paid_call(unit + f"-a{index}", model, prompt, phase)
        attempts.append(result["unit"])
        if not result.get("completed_at"):
            validation = {"status": "interrupted_unknown", "ratings": None}
            break
        response = result["response"]
        status = response["status"]
        answer = normalized_response(response, model["service"])
        retryable = status == 0 or status == 429 or 500 <= status < 600
        if status == 200 and not response["data"].get("error"):
            validation = recover(answer["text"], answer["finish"])
            break
        validation = {"status": "http_error", "ratings": None}
        if not retryable or index == 2:
            break
        delay = response.get("headers", {}).get("retry-after")
        try:
            wait = max(10, float(delay or 10))
        except ValueError:
            wait = 60
        error = response.get("data", {}).get("error") or {}
        for detail in error.get("details", []):
            if str(detail.get("@type", "")).endswith("RetryInfo"):
                value = str(detail.get("retryDelay", "")).removesuffix("s")
                try:
                    wait = max(wait, float(value))
                except ValueError:
                    pass
        if wait > 60:
            raise RuntimeError("Provider requests a longer pause; preserve attempt and resume later")
        time.sleep(wait)
    row = {"unit": unit, "model_id": model["id"], "phase": phase, "repetition": repetition,
           "attempt_units": attempts, "terminal_unit": result["unit"], "completed_at": now(), "validation": validation}
    write_json(path, row)
    print(unit, validation["status"], flush=True)
    return row


def freeze(config):
    if (DATA / "frozen_manifest.json").exists():
        raise RuntimeError("Current-model study already frozen")
    included, excluded, pilot_sum = [], [], 0.0
    for model in config["models"]:
        name = f"setup-{model['id']}-{key(model, config['prompt'])}"
        run = load(DATA / "runs" / (name + ".json"))
        terminal = load(DATA / "attempts" / (run["terminal_unit"] + ".json"))
        if terminal.get("response", {}).get("status") == 200 and not terminal["response"]["data"].get("error"):
            included.append(model)
            pilot_sum += terminal["budget_usd"]
        else:
            excluded.append({"model": model["model"], "id": model["id"], "reason": "Final setup availability/control failure"})
    forecast = total() + 1.2 * config["main_attempts_per_model"] * pilot_sum
    if forecast > config["budget_operating_usd"]:
        raise RuntimeError(f"Measured setup forecast ${forecast:.4f} does not fit the authorized allocation")
    rng, schedule = random.Random(config["schedule_seed"]), []
    for rep in range(1, config["main_attempts_per_model"] + 1):
        order = [m["id"] for m in included]
        rng.shuffle(order)
        schedule.extend({"model_id": model, "repetition": rep, "unit": f"main-{model}-{rep:02}"} for model in order)
    names = ["modern_io.py", "collect_modern.py", "prepare_modern.py", "modern_protocol.md", "recovery.py", "independent_reader.py", "validated_recovery.py", "data/instrument.json"]
    frozen = {**config, "models": included, "setup_excluded": excluded, "frozen_at": now(), "schedule": schedule,
              "pilot_based_forecast_usd": forecast,
              "hashes": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in names}}
    write_json(DATA / "frozen_manifest.json", frozen)
    (DATA / "protocol_at_freeze.md").write_text((ROOT / "modern_protocol.md").read_text())
    print(f"Frozen {len(included)} models, {len(schedule)} main attempts; buffered forecast ${forecast:.4f}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("setup", "freeze", "main", "status"))
    args = parser.parse_args()
    config = load(DATA / ("frozen_manifest.json" if args.action == "main" else "candidates.json"))
    if args.action == "freeze":
        freeze(config)
        return
    if args.action == "status":
        runs = [load(p) for p in (DATA / "runs").glob("*.json")]
        print({"main_attempts": sum(r["phase"] == "main" for r in runs), "setup_attempts": sum(r["phase"] == "setup" for r in runs),
               "total_ledger_usd": total(), "paid_request_records": len(records())})
        return
    models = {m["id"]: m for m in config["models"]}
    if args.action == "main":
        for name, expected in config["hashes"].items():
            path = DATA / "protocol_at_freeze.md" if name == "modern_protocol.md" else ROOT / name
            assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, name
    else:
        assert not (DATA / "frozen_manifest.json").exists()
    with ThreadPoolExecutor(max_workers=3) as pool:
        if args.action == "setup":
            futures = [pool.submit(run_unit, model, config["prompt"], "setup", 0) for model in models.values()]
            for future in futures:
                future.result()
        else:
            for rep in range(1, config["main_attempts_per_model"] + 1):
                entries = [e for e in config["schedule"] if e["repetition"] == rep]
                futures = [pool.submit(run_unit, models[e["model_id"]], config["prompt"], "main", rep) for e in entries]
                for future in futures:
                    future.result()


if __name__ == "__main__":
    with (DATA / "collection.lock").open("a") as collection_lock:
        fcntl.flock(collection_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        main()
