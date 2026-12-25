#!/usr/bin/env python3
"""Print technical setup/cost diagnostics without trait scores."""

import argparse
import json

from modern_io import records, total, reconcile_zero_quota_denials, normalized_response


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reconcile-zero-quota", action="store_true")
    args = parser.parse_args()
    if args.reconcile_zero_quota:
        print("Explicit zero-quota denial adjustments:", len(reconcile_zero_quota_denials()))
    for row in sorted(records(), key=lambda r: r["started_at"]):
        if row["phase"] != "setup":
            continue
        answer = normalized_response(row.get("response", {}), row["service"])
        print(json.dumps({"unit": row["unit"], "model": row["label"], "status": row.get("response", {}).get("status"),
                          "finish": answer["finish"], "input_tokens": answer.get("input_tokens"),
                          "output_tokens": answer.get("output_tokens"), "reasoning_tokens": answer.get("reasoning_tokens"),
                          "tier": answer.get("service_tier"), "estimate_usd": row.get("estimated_cost_usd"),
                          "reported_usd": row.get("reported_cost_usd")}))
    print("Cumulative ledger:", total())


if __name__ == "__main__":
    main()
