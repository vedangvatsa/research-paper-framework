#!/usr/bin/env python3
"""Budget-bounded sequential collection with persistent reservations and resume IDs."""

import argparse
import fcntl
import hashlib
import json
import math
import random
import time
import uuid
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

from api_support import ROOT, now, request, write_json
from prepare_study import digest
from scoring import validate

DATA = ROOT / "data"


def load(path):
    return json.loads(path.read_text())


def envelope(model):
    payload = model["payload"]
    prompt_bound = sum(len(m["content"].encode()) for m in payload["messages"]) + 512
    output_bound = payload.get("max_tokens", payload.get("max_completion_tokens"))
    return 1.05 * (prompt_bound * model["price_per_token"]["prompt"]
                   + output_bound * model["price_per_token"]["completion"])


def budget_total(attempts):
    # Persist an attempt BEFORE sending. An interrupted attempt keeps its envelope.
    return sum(a.get("budget_usd", a["reserved_usd"]) for a in attempts)


def authorize(spent, reservation, cap):
    if any(not math.isfinite(v) or v < 0 for v in (spent, reservation, cap)):
        raise RuntimeError("Invalid budget quantity")
    if spent + reservation > cap + 1e-12:
        raise RuntimeError(f"Budget stop: {spent:.6f} + {reservation:.6f} exceeds {cap:.2f}")


def attempt_records():
    return [load(path) for path in sorted((DATA / "attempts").glob("*.json"))]


def extract(result, service):
    body = result["data"]
    if service == "cohere":
        text = "".join(c.get("text", "") for c in body.get("message", {}).get("content", []) if c.get("type") == "text")
        usage = (body.get("usage") or {}).get("billed_units") or {}
        return text, body.get("finish_reason"), usage.get("input_tokens"), usage.get("output_tokens")
    choice = (body.get("choices") or [{}])[0]
    usage = body.get("usage") or {}
    return choice.get("message", {}).get("content"), choice.get("finish_reason"), usage.get("prompt_tokens"), usage.get("completion_tokens")


def retry_delay(headers):
    value = next((v for k, v in headers.items() if k.lower() == "retry-after"), None)
    if not value:
        return 8.0
    try:
        delay = float(value)
    except ValueError:
        delay = (parsedate_to_datetime(value) - datetime.now(timezone.utc)).total_seconds()
    return max(8.0, delay)


def eligible_retry(status):
    return status == 0 or status == 429 or 500 <= status < 600


def remote_budget(config, model):
    result = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
    if result["status"] != 200:
        raise RuntimeError("Cannot verify OpenRouter remaining allowance")
    key = result["data"]["data"]
    usage = float(key["usage"])
    write_json(DATA / "latest_balance.json", {
        "checked_at": now(), "usage_usd": usage, "limit_remaining_usd": key.get("limit_remaining"),
        "initial_usage_usd": config["openrouter_initial_usage_usd"],
    })
    authorize(usage - config["openrouter_initial_usage_usd"], envelope(model), config["operating_cap_usd"])
    if key.get("limit_remaining") is not None:
        authorize(0, envelope(model), float(key["limit_remaining"]))


def run_unit(config, model, stage, repetition, unit):
    destination = DATA / "runs" / (unit + ".json")
    if destination.exists():
        record = load(destination)
        if record["request_sha256"] != digest(model["payload"]):
            raise RuntimeError("Attempt to change an existing administration")
        return record, False
    prior = [a for a in attempt_records() if a["unit"] == unit]
    terminal = None
    for attempt in prior:
        if attempt.get("completed_at") and not eligible_retry(attempt["response"]["status"]):
            terminal = attempt
    # A completed response survived but its unit summary did not. Rebuild without inference.
    if terminal is None and any(not a.get("completed_at") for a in prior):
        terminal = next(a for a in prior if not a.get("completed_at"))
        terminal = {**terminal, "validation": {"status": "interrupted_unknown", "ratings": None}}
    if terminal is None and len(prior) >= 2:
        terminal = prior[-1]
    while terminal is None and len(prior) < 2:
        if prior:
            delay = retry_delay(prior[-1]["response"].get("headers", {}))
            elapsed = (datetime.now(timezone.utc) - datetime.fromisoformat(prior[-1]["completed_at"])).total_seconds()
            if delay - elapsed > 60:
                raise RuntimeError("Rate limit requires a longer pause; resume later with the same key")
            time.sleep(max(0, delay - elapsed))
        reservation = envelope(model)
        authorize(budget_total(attempt_records()), reservation, config["operating_cap_usd"])
        if model["service"] == "openrouter":
            remote_budget(config, model)
        attempt = {"id": uuid.uuid4().hex, "unit": unit, "stage": stage, "repetition": repetition,
                   "model_id": model["id"], "model": model["model"], "service": model["service"],
                   "provider_tag": model["provider_tag"], "request_sha256": digest(model["payload"]),
                   "started_at": now(), "reserved_usd": reservation, "request": model["payload"]}
        path = DATA / "attempts" / (attempt["id"] + ".json")
        write_json(path, attempt)
        start = time.monotonic()
        response = request(model["url"], model["credential_name"], model["payload"], timeout=120)
        text, finish, input_tokens, output_tokens = extract(response, model["service"])
        parsed = validate(text, finish) if response["status"] == 200 else {"status": "http_error", "ratings": None}
        if response["data"].get("error"):
            parsed = {"status": "http_error", "ratings": None}
        price = model["price_per_token"]
        estimate = None if input_tokens is None or output_tokens is None else input_tokens * price["prompt"] + output_tokens * price["completion"]
        reported = (response["data"].get("usage") or {}).get("cost") if model["service"] == "openrouter" else None
        cost = reported if isinstance(reported, (int, float)) and reported >= 0 else estimate
        attempt.update({"completed_at": now(), "elapsed_seconds": time.monotonic() - start,
                        "response": response, "validation": parsed, "finish_reason": finish,
                        "input_tokens": input_tokens, "output_tokens": output_tokens,
                        "reported_cost_usd": reported, "catalog_estimated_cost_usd": estimate,
                        "budget_usd": cost if cost is not None else reservation})
        write_json(path, attempt)
        prior.append(attempt)
        if not eligible_retry(response["status"]) or len(prior) == 2:
            terminal = attempt
    record = {"unit": unit, "stage": stage, "repetition": repetition, "model_id": model["id"],
              "request_sha256": digest(model["payload"]), "finished_at": now(),
              "attempt_ids": [a["id"] for a in prior], "terminal_attempt_id": terminal["id"],
              "validation": terminal["validation"]}
    write_json(destination, record)
    print(f'{unit}: {record["validation"]["status"]}; budget accounted ${budget_total(attempt_records()):.6f}', flush=True)
    # All providers use one credential. This floor plus sequential latency limits burst load.
    time.sleep(3)
    return record, True


def freeze(config):
    destination = DATA / "frozen_manifest.json"
    if destination.exists():
        raise RuntimeError("Already frozen")
    accepted, excluded = [], []
    for model in config["models"]:
        unit = "setup-" + model["id"] + "-" + digest(model["payload"])[:10]
        record = load(DATA / "runs" / (unit + ".json"))
        terminal = load(DATA / "attempts" / (record["terminal_attempt_id"] + ".json"))
        if terminal.get("response", {}).get("status") == 200 and not terminal["response"]["data"].get("error"):
            accepted.append(model)
        else:
            excluded.append({"model": model["model"], "reason": "Setup API access/control failure", "setup_unit": unit})
    if not accepted:
        raise RuntimeError("No reachable candidates")
    setup_cost = budget_total(attempt_records())
    # Cost-only forecast with a 50% buffer; never inspect personality scores here.
    selected_cost = 0
    for model in accepted:
        records = [a for a in attempt_records() if a["model_id"] == model["id"] and a.get("completed_at")]
        selected_cost += max(a["budget_usd"] for a in records)
    forecast = setup_cost + 1.5 * config["repetitions"] * selected_cost
    authorize(0, forecast, config["operating_cap_usd"])
    schedule, rng = [], random.Random(config["schedule_seed"])
    for repetition in range(1, config["repetitions"] + 1):
        order = [m["id"] for m in accepted]
        rng.shuffle(order)
        schedule.extend({"model_id": model, "repetition": repetition, "unit": f"main-{model}-{repetition:02}"} for model in order)
    files = ["api_support.py", "prepare_study.py", "collect.py", "scoring.py", "test_study.py", "research_protocol.md", "data/instrument.json", "data/prompt.txt"]
    hashes = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in files}
    frozen = {**config, "frozen_at": now(), "models": accepted, "excluded": excluded,
              "forecast_with_50_percent_buffer_usd": forecast, "schedule": schedule, "file_sha256": hashes}
    write_json(destination, frozen)
    (DATA / "protocol_at_freeze.md").write_text((ROOT / "research_protocol.md").read_text())
    print(f'Frozen {len(accepted)} models, {len(schedule)} administrations; cost forecast with buffer ${forecast:.4f}')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("setup", "freeze", "main", "status"))
    parser.add_argument("--models", help="Comma-separated candidate IDs, setup only")
    parser.add_argument("--limit", type=int, default=1000, help="Maximum new administrations this invocation")
    args = parser.parse_args()
    with (DATA / "collection.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        config = load(DATA / ("frozen_manifest.json" if args.action == "main" else "candidates.json"))
        if args.action == "freeze":
            freeze(config)
            return
        if args.action == "status":
            records = [load(path) for path in (DATA / "runs").glob("*.json")]
            print(json.dumps({"completed_main": sum(r["stage"] == "main" for r in records),
                              "setup_administrations": sum(r["stage"] == "setup" for r in records),
                              "http_attempts": len(attempt_records()),
                              "budget_accounted_usd": budget_total(attempt_records())}, indent=2))
            return
        if args.action == "main":
            for name, expected in config["file_sha256"].items():
                if name == "research_protocol.md":
                    name = "data/protocol_at_freeze.md"
                if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
                    raise RuntimeError("Frozen artifact changed: " + name)
            if args.models:
                raise RuntimeError("Main schedule cannot be selectively sampled")
            schedule = config["schedule"]
        else:
            if (DATA / "frozen_manifest.json").exists():
                raise RuntimeError("Setup is closed after freeze")
            chosen = set(args.models.split(",")) if args.models else {m["id"] for m in config["models"]}
            schedule = [{"model_id": m["id"], "repetition": 0,
                         "unit": "setup-" + m["id"] + "-" + digest(m["payload"])[:10]}
                        for m in config["models"] if m["id"] in chosen]
        models = {m["id"]: m for m in config["models"]}
        new = 0
        for entry in schedule:
            if new >= args.limit:
                break
            _, ran = run_unit(config, models[entry["model_id"]], args.action, entry["repetition"], entry["unit"])
            new += int(ran)


if __name__ == "__main__":
    main()
