#!/usr/bin/env python3
"""Measure recoverable formatting and complete-domain coverage in the first cohort."""

import json
from collections import Counter

from api_support import ROOT, now, write_json
from collect import extract, load
from recovery import recover
from scoring import TRAITS, score


def main():
    manifest = load(ROOT / "data/frozen_manifest.json")
    items = load(ROOT / "data/instrument.json")
    models = {m["id"]: m for m in manifest["models"]}
    records, counts = [], {model: Counter() for model in models}
    for entry in manifest["schedule"]:
        run = load(ROOT / "data/runs" / (entry["unit"] + ".json"))
        attempt = load(ROOT / "data/attempts" / (run["terminal_attempt_id"] + ".json"))
        result = attempt.get("response", {})
        if result.get("status") == 200 and not result["data"].get("error"):
            text, finish, _, _ = extract(result, models[entry["model_id"]]["service"])
            parsed = recover(text, finish)
        else:
            parsed = {"status": run["validation"]["status"], "ratings": None, "recovered": False}
        domains = score(parsed["ratings"], items)
        for trait, value in domains.items():
            counts[entry["model_id"]][trait] += value["mean"] is not None
        records.append({"unit": entry["unit"], "old_status": run["validation"]["status"],
                        "new_status": parsed["status"], "recovered": parsed["recovered"],
                        "normalizations": parsed.get("normalizations", [])})
    model_rows = [{"model_id": key, "label": model["label"], "counts": [counts[key][t] for t in TRAITS],
                   "minimum_domain_n": min(counts[key][t] for t in TRAITS)} for key, model in models.items()]
    result = {"audited_at": now(), "format_recovered_administrations": sum(r["recovered"] for r in records),
              "normalized_valid_administrations": sum(r["new_status"] == "valid" for r in records),
              "threshold_counts": {str(n): sum(m["minimum_domain_n"] >= n for m in model_rows) for n in (2, 5, 8, 10)},
              "models": model_rows, "records": records}
    write_json(ROOT / "results/revision_v2/initial_coverage_audit.json", result)
    print(json.dumps({k: v for k, v in result.items() if k != "records"}, indent=2))


if __name__ == "__main__":
    main()
