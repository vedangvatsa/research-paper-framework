#!/usr/bin/env python3
"""Read-only progress/accounting for the unfinished follow-up; no API calls."""

import json
from collections import Counter
from decimal import Decimal

from api_support import ROOT, now, write_json


def main():
    folder = ROOT / "data/completion_pilot"
    manifest = json.loads((folder / "frozen_manifest.json").read_text())
    authorization = json.loads((folder / "authorization.json").read_text())
    records = [json.loads(p.read_text()) for p in (folder / "attempts").glob("*.json")]
    completed, missing, statuses = [], [], Counter()
    for entry in manifest["schedule"]:
        path = folder / "runs" / (entry["unit"] + ".json")
        if path.exists():
            row = json.loads(path.read_text())
            statuses[row["validation"]["status"]] += 1
            completed.append(entry["unit"])
        else:
            missing.append(entry)
    value = sum((Decimal(str(r.get("budget_usd", r["reserved_usd"]))) for r in records), Decimal(0))
    baseline = Decimal(authorization["prior_conservative_usd"])
    report = {"checked_at": now(), "status": "complete" if not missing else "incomplete", "planned_main_administrations": len(manifest["schedule"]),
              "recorded_main_administrations": len(completed), "main_statuses": dict(statuses), "unsent_main_administrations": missing,
              "paid_attempt_records": len(records), "phases": dict(Counter(r["phase"] for r in records)), "additional_conservative_usd": str(value),
              "cumulative_conservative_usd": str(baseline + value), "additional_authorization_usd": authorization["additional_cap_usd"],
              "remaining_additional_authorization_usd": str(Decimal(authorization["additional_cap_usd"]) - value),
              "publication_scope": "Current paper analyzes the completed 460-attempt comparison. This unfinished instruction pilot is retained separately and has no final reported effects."}
    write_json(ROOT / "results/completion_pilot/progress.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
