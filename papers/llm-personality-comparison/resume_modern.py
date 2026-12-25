#!/usr/bin/env python3
"""Resume sequentially using reconciled historical usage for the key-specific gate."""

import fcntl
import hashlib

from api_support import ROOT, now, request, write_json
from collect_modern import load, run_unit
import modern_io as io


def main():
    with (io.DATA / "collection.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        config = load(io.DATA / "frozen_manifest.json")
        for name, expected in config["hashes"].items():
            path = io.DATA / "protocol_at_freeze.md" if name == "modern_protocol.md" else ROOT / name
            assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, name
        router = [r for r in io.records() if r["service"] == "openrouter"]
        assert all(r.get("completed_at") and r.get("reported_cost_usd") is not None for r in router)
        captured = sum(r["reported_cost_usd"] for r in router)
        historical = load(ROOT / "results/revision_v2/account_reconciliation.json")["usage_usd"]
        response = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
        assert response["status"] == 200
        account = response["data"]["data"]
        assert abs(account["usage"] - historical - captured) < 1e-8, "Account readback has not reconciled"
        old_summary = load(ROOT / "results/revision_v2/summary.json")
        historical_direct_valuation = sum(row["conservative_ledger_usd"] for row in old_summary["costs"] if row["service"] in ("groq", "cohere"))
        reconciled_global_baseline = historical + historical_direct_valuation
        assert reconciled_global_baseline <= io.BASELINE_USD
        write_json(io.DATA / "key_budget_reconciliation.json", {
            "checked_at": now(), "previous_conservative_key_baseline_usd": io.OPENROUTER_BASELINE_USD,
            "reconciled_historical_key_usage_usd": historical, "current_key_usage_usd": account["usage"],
            "current_key_remaining_usd": account["limit_remaining"], "new_captured_receipts_usd": captured,
            "previous_global_baseline_usd": io.BASELINE_USD,
            "historical_direct_api_valuation_usd": historical_direct_valuation,
            "reconciled_global_baseline_usd": reconciled_global_baseline,
            "released_historical_uncertainty_reserve_usd": io.BASELINE_USD - reconciled_global_baseline,
            "basis": "Current account usage equals historical account usage plus every new receipt. Replace resolved historical reservation estimates with that confirmed historical usage. Retain direct-provider valuations and every unknown new-generation reservation. The $0.98 operating and $1 authorization ceilings stay fixed.",
            "execution": "Remaining scheduled units executed sequentially to avoid temporary concurrent-reservation blockage",
        })
        io.OPENROUTER_BASELINE_USD = historical
        io.BASELINE_USD = reconciled_global_baseline
        models = {m["id"]: m for m in config["models"]}
        for entry in config["schedule"]:
            run_unit(models[entry["model_id"]], config["prompt"], "main", entry["repetition"])
        print("All current-model units complete; cumulative conservative ledger", io.total())


if __name__ == "__main__":
    main()
