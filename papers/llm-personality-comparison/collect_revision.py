#!/usr/bin/env python3
"""Cumulative-budget extension with bounded concurrent HTTP requests and preserved originals."""

import argparse
import fcntl
import hashlib
import math
import random
import threading
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

from api_support import ROOT, now, request, write_json
from collect import authorize, budget_total, eligible_retry, envelope, extract, load, retry_delay
from prepare_study import digest
from recovery import recover
from scoring import validate

DATA = ROOT / "data/revision_v2"


class Ledger:
    def __init__(self, config, directory=DATA):
        self.config, self.directory = config, directory
        self.lock = threading.Lock()
        self.last_launch = 0.0

    def records(self):
        return [load(path) for path in (self.directory / "attempts").glob("*.json")]

    def total(self):
        return self.config["original_budget_accounted_usd"] + budget_total(self.records())

    def reserve(self, model, unit, stage, repetition, *, check_remote=True):
        with self.lock:
            reservation = envelope(model)
            authorize(self.total(), reservation, self.config["operating_cap_usd"])
            if check_remote:
                result = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
                if result["status"] != 200:
                    raise RuntimeError("Cannot verify current key allowance")
                key = result["data"]["data"]
                authorize(float(key["usage"]) - self.config["openrouter_initial_usage_usd"], reservation, .48)
                if key.get("limit_remaining") is not None:
                    authorize(0, reservation, float(key["limit_remaining"]))
                write_json(self.directory / "latest_balance.json", {"checked_at": now(), **{
                    k: key[k] for k in ("usage", "limit", "limit_remaining")}})
            wait = self.config.get("minimum_launch_interval_seconds", 2) - (time.monotonic() - self.last_launch)
            if wait > 0:
                time.sleep(wait)
            attempt = {"id": uuid.uuid4().hex, "unit": unit, "stage": stage, "repetition": repetition,
                       "model_id": model["id"], "model": model["model"], "service": model["service"],
                       "provider_tag": model["provider_tag"], "started_at": now(),
                       "reserved_usd": reservation, "request": model["payload"],
                       "request_sha256": digest(model["payload"])}
            write_json(self.directory / "attempts" / (attempt["id"] + ".json"), attempt)
            self.last_launch = time.monotonic()
            return attempt

    def finish(self, attempt):
        with self.lock:
            write_json(self.directory / "attempts" / (attempt["id"] + ".json"), attempt)
            authorize(self.total(), 0, self.config["operating_cap_usd"])


def run_unit(ledger, model, stage, repetition):
    unit = f"{stage}-{model['id']}-{repetition:02}" if stage == "main" else "setup-" + model["id"] + "-" + digest(model["payload"])[:10]
    path = ledger.directory / "runs" / (unit + ".json")
    if path.exists():
        record = load(path)
        assert record["request_sha256"] == digest(model["payload"])
        return record
    prior = sorted([a for a in ledger.records() if a["unit"] == unit], key=lambda a: a["started_at"])
    terminal = next((a for a in reversed(prior) if a.get("completed_at") and not eligible_retry(a["response"]["status"])), None)
    if terminal is None and any(not a.get("completed_at") for a in prior):
        interrupted = next(a for a in prior if not a.get("completed_at"))
        terminal = {**interrupted, "validation": {"status": "interrupted_unknown", "ratings": None, "recovered": False}}
    if terminal is None and len(prior) >= 2:
        terminal = prior[-1]
    while terminal is None:
        if prior:
            wait = retry_delay(prior[-1]["response"].get("headers", {}))
            elapsed = (datetime.now(timezone.utc) - datetime.fromisoformat(prior[-1]["completed_at"])).total_seconds()
            if wait - elapsed > 60:
                raise RuntimeError("Server requested a longer pause; resume with the same credential later")
            time.sleep(max(0, wait - elapsed))
        attempt = ledger.reserve(model, unit, stage, repetition)
        started = time.monotonic()
        response = request(model["url"], model["credential_name"], model["payload"], timeout=120)
        text, finish, input_tokens, output_tokens = extract(response, model["service"])
        if response["status"] == 200 and not response["data"].get("error"):
            parsed, strict = recover(text, finish), validate(text, finish)
        else:
            parsed = {"status": "http_error", "ratings": None, "recovered": False}
            strict = {"status": "http_error", "ratings": None}
        reported = (response["data"].get("usage") or {}).get("cost")
        price = model["price_per_token"]
        estimate = None if input_tokens is None or output_tokens is None else input_tokens * price["prompt"] + output_tokens * price["completion"]
        cost = reported if type(reported) in (int, float) and math.isfinite(reported) and reported >= 0 else estimate
        attempt.update({"completed_at": now(), "elapsed_seconds": time.monotonic() - started,
                        "response": response, "validation": parsed, "strict_validation": strict,
                        "finish_reason": finish, "input_tokens": input_tokens, "output_tokens": output_tokens,
                        "reported_cost_usd": reported, "catalog_estimated_cost_usd": estimate,
                        "budget_usd": cost if cost is not None else attempt["reserved_usd"]})
        ledger.finish(attempt)
        prior.append(attempt)
        if not eligible_retry(response["status"]) or len(prior) == 2:
            terminal = attempt
    record = {"unit": unit, "stage": stage, "repetition": repetition, "model_id": model["id"],
              "request_sha256": digest(model["payload"]), "finished_at": now(),
              "attempt_ids": [a["id"] for a in prior], "terminal_attempt_id": terminal["id"],
              "validation": terminal["validation"]}
    write_json(path, record)
    print(f'{unit}: {record["validation"]["status"]}; cumulative budget ${ledger.total():.6f}', flush=True)
    return record


def freeze(config):
    if (DATA / "frozen_manifest.json").exists():
        raise RuntimeError("Extension already frozen")
    accepted, excluded = [], []
    for model in config["models"]:
        unit = "setup-" + model["id"] + "-" + digest(model["payload"])[:10]
        run = load(DATA / "runs" / (unit + ".json"))
        attempt = load(DATA / "attempts" / (run["terminal_attempt_id"] + ".json"))
        if attempt.get("response", {}).get("status") == 200 and not attempt["response"]["data"].get("error"):
            accepted.append(model)
        else:
            excluded.append({"model_id": model["id"], "model": model["model"], "reason": "Setup access/control failure"})
    if not accepted:
        raise RuntimeError("No accessible configurations")
    remaining_envelope = 10 * sum(envelope(model) for model in accepted)
    authorize(Ledger(config).total(), remaining_envelope, config["operating_cap_usd"])
    schedule, rng = [], random.Random(config["schedule_seed"])
    for repetition in range(1, 11):
        order = [m["id"] for m in accepted]
        rng.shuffle(order)
        schedule.extend({"unit": f"main-{model}-{repetition:02}", "model_id": model, "repetition": repetition} for model in order)
    files = ["api_support.py", "collect.py", "scoring.py", "prepare_study.py", "recovery.py", "test_recovery.py",
             "prepare_revision.py", "collect_revision.py", "test_revision.py", "revision_protocol.md", "data/instrument.json"]
    hashes = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in files}
    frozen = {**config, "frozen_at": now(), "models": accepted, "setup_excluded": excluded,
              "schedule": schedule, "file_sha256": hashes}
    write_json(DATA / "frozen_manifest.json", frozen)
    (DATA / "protocol_at_freeze.md").write_text((ROOT / "revision_protocol.md").read_text())
    print(f"Frozen {len(accepted)} additional models and {len(schedule)} main administrations")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("setup", "freeze", "main", "status"))
    parser.add_argument("--blocks", type=int, default=10, help="Maximum not-yet-complete blocks this invocation")
    args = parser.parse_args()
    with (DATA / "collection.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        config = load(DATA / ("frozen_manifest.json" if args.action == "main" else "candidates.json"))
        ledger = Ledger(config)
        if args.action == "freeze":
            freeze(config)
            return
        if args.action == "status":
            runs = [load(p) for p in (DATA / "runs").glob("*.json")]
            print({"main": sum(r["stage"] == "main" for r in runs), "setup": sum(r["stage"] == "setup" for r in runs),
                   "attempts": len(ledger.records()), "cumulative_budget_usd": ledger.total()})
            return
        if args.action == "main":
            for name, expected in config["file_sha256"].items():
                path = DATA / "protocol_at_freeze.md" if name == "revision_protocol.md" else ROOT / name
                assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, "Frozen artifact changed: " + name
        else:
            assert not (DATA / "frozen_manifest.json").exists(), "Setup closed after freeze"
        models = {m["id"]: m for m in config["models"]}
        with ThreadPoolExecutor(max_workers=config["max_workers"]) as pool:
            if args.action == "setup":
                futures = [pool.submit(run_unit, ledger, model, "setup", 0) for model in models.values()]
                for future in futures:
                    future.result()
            else:
                blocks = 0
                for repetition in range(1, 11):
                    pending = [e for e in config["schedule"] if e["repetition"] == repetition and not (DATA / "runs" / (e["unit"] + ".json")).exists()]
                    if not pending:
                        continue
                    if blocks >= args.blocks:
                        break
                    futures = [pool.submit(run_unit, ledger, models[e["model_id"]], "main", repetition) for e in pending]
                    for future in futures:
                        future.result()
                    blocks += 1


if __name__ == "__main__":
    main()
