#!/usr/bin/env python3
"""Verify retained unfinished-pilot records without purchasing or resuming calls."""

import hashlib
import json
from collections import Counter
from decimal import Decimal

from api_support import ROOT, now, write_json
from full_audit import check
from independent_reader import extract_literal_ratings
from verify_modern import independent_text


def load(path):
    return json.loads(path.read_text())


def main():
    folder = ROOT / "data/completion_pilot"
    manifest = load(folder / "frozen_manifest.json")
    for name, digest in {**manifest["hashes"], **manifest["repair_hashes"]}.items():
        path = folder / "protocol_at_prepare.md" if name == "completion_protocol.md" else ROOT / name
        check(hashlib.sha256(path.read_bytes()).hexdigest() == digest, "Pilot source changed: " + name)
    models = {m["id"]: m for m in manifest["models"]}
    attempts = {p.stem: load(p) for p in (folder / "attempts").glob("*.json")}
    schedule = {r["unit"]: r for r in manifest["schedule"]}
    used, main_statuses, main_count = [], Counter(), 0
    receipts, spent = [], Decimal(0)
    for path in (folder / "runs").glob("*.json"):
        run = load(path)
        chain = [attempts[name] for name in run["attempt_units"]]
        check(run["terminal_unit"] == run["attempt_units"][-1] and 1 <= len(chain) <= 2, "Bad pilot terminal/retry chain")
        for index, record in enumerate(chain):
            used.append(record["unit"])
            check(record["phase"] == run["phase"] and record["condition"] == run["condition"] and record["model_id"] == run["model_id"], "Pilot run identity differs")
            check(record["request_sha256"] == hashlib.sha256(json.dumps(record["request"], sort_keys=True).encode()).hexdigest(), "Pilot request hash differs")
            check(record["request"]["messages"] == [{"role": "user", "content": manifest["prompts"][run["condition"]]}], "Pilot prompt/history differs")
            if index:
                previous_status = chain[index-1]["response"]["status"]
                check(previous_status == 429 or 500 <= previous_status < 600, "Unexpected substantive/unknown-outcome replay")
                check(chain[index-1]["request"] == record["request"], "Retry changed parameters")
            if run["phase"] == "main":
                check(record["config"] == models[run["model_id"]] and record["started_at"] > manifest["frozen_at"], "Main pilot differs from freeze")
        terminal = chain[-1]
        text, finish = independent_text(terminal)
        answer = extract_literal_ratings(text, finish) if text is not None else None
        check(answer == run["validation"]["ratings"], "Pilot literal values disagree with stored validation")
        if run["phase"] == "main":
            entry = schedule[run["unit"]]
            check((entry["model_id"], entry["condition"], entry["repetition"]) == (run["model_id"], run["condition"], run["repetition"]), "Pilot slot mismatch")
            main_count += 1
            main_statuses["valid" if answer is not None else "unusable"] += 1
    check(Counter(used) == Counter({name: 1 for name in attempts}), "Orphan or multiply counted pilot attempt")
    for name, record in attempts.items():
        config = record["config"]
        prompt = record["request"]["messages"][0]["content"]
        expected_reserve = Decimal("1.05") * ((len(prompt.encode()) + 1024) * Decimal(str(config["rates"]["input"])) * Decimal("1.25") + config["max_output_tokens"] * Decimal(str(config["rates"]["output"])))
        reserve = Decimal(str(record["reserved_usd"]))
        check(abs(reserve - expected_reserve) < Decimal("1e-12"), "Pilot envelope differs")
        body = record.get("response", {}).get("data", {})
        cost = (body.get("usage") or {}).get("cost")
        expected = Decimal(str(cost)) if cost is not None else reserve
        check(Decimal(str(record.get("budget_usd", reserve))) == expected, "Pilot receipt/reservation accounting differs")
        check(0 <= expected <= reserve + Decimal("1e-12"), "Pilot cost outside reservation")
        spent += expected
        if body.get("id"):
            receipts.append(body["id"])
    check(len(receipts) == len(set(receipts)), "Duplicate pilot receipt ID")
    missing = [unit for unit in schedule if not (folder / "runs" / (unit + ".json")).exists()]
    check(all(not any(p.name.startswith(unit + "-") for p in (folder / "attempts").glob("*.json")) for unit in missing), "Unsent slot has an unaccounted request")
    authorization = load(folder / "authorization.json")
    check(spent <= Decimal(authorization["operating_additional_cap_usd"]), "Pilot exceeded operating budget")
    report = {"checked_at": now(), "planned_main": len(schedule), "recorded_main": main_count, "independent_main_statuses": dict(main_statuses),
              "unsent_units": missing, "request_records_checked": len(attempts), "literal_reader_agrees": True, "frozen_sources_and_schedule_verified": True,
              "additional_conservative_usd": str(spent), "cumulative_conservative_usd": str(Decimal(authorization["prior_conservative_usd"]) + spent),
              "scope": "Integrity and accounting of retained partial records only; the experiment remains unfinished and no final condition-effect finding is asserted"}
    write_json(ROOT / "results/factcheck_all5/pilot_integrity.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
