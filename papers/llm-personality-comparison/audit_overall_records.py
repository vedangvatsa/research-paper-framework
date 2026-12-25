"""Whole-project accounting and follow-up provenance, with no network access."""

import hashlib
import json
from collections import Counter
from decimal import Decimal

import audit_modern_details as modern_audit
from api_support import ROOT, write_json
from analyze_results import write_csv
from full_audit import check

OUT = ROOT / "results/overall"
DIRECTORIES = ("data", "data/revision_v2", "data/modern", "data/frontier", "data/step_followup", "data/step_8192", "data/affordable_additions")


def load(path):
    return json.loads(path.read_text())


def audit_records():
    costs, breakdown = [], []
    total = Decimal(0)
    original_data = modern_audit.DATA
    for directory in DIRECTORIES:
        folder = ROOT / directory
        manifest = load(folder / "frozen_manifest.json")
        recent = directory not in ("data", "data/revision_v2")
        attempts = {path.stem: load(path) for path in (folder / "attempts").glob("*.json")}
        runs = [load(path) for path in (folder / "runs").glob("*.json")]
        for name, digest in manifest["hashes" if recent else "file_sha256"].items():
            path = folder / "protocol_at_freeze.md" if name.endswith("protocol.md") else ROOT / name
            check(hashlib.sha256(path.read_bytes()).hexdigest() == digest, "Frozen follow-up source differs: " + name)
        if recent:
            try:
                modern_audit.DATA = folder
                modern_audit.validate_provenance(manifest, {m["id"]: m for m in manifest["models"]})
            finally:
                modern_audit.DATA = original_data
            if directory == "data/modern":
                # Independently recompute direct-provider token valuations and
                # the two documented zero-quota adjustments as well as receipts.
                modern_audit.audit_money(attempts, load(ROOT / "results/modern/summary.json"))
        else:
            used = []
            for run in runs:
                chain = [attempts[name] for name in run["attempt_ids"]]
                check(1 <= len(chain) <= 2 and run["terminal_attempt_id"] == chain[-1]["id"], "Legacy chain differs")
                for index, attempt in enumerate(chain):
                    used.append(attempt["id"])
                    check(attempt["unit"] == run["unit"] and attempt["stage"] == run["stage"], "Legacy run identity differs")
                    check(attempt["request_sha256"] == run["request_sha256"] == hashlib.sha256(json.dumps(attempt["request"], sort_keys=True).encode()).hexdigest(), "Legacy request hash differs")
                    if index:
                        previous = chain[index - 1]
                        status = previous.get("response", {}).get("status", 0)
                        check(status in (0, 429) or 500 <= status < 600, "Substantive response was retried")
                        check(previous["request"] == attempt["request"], "Retry changed request")
            check(Counter(used) == Counter({name: 1 for name in attempts}), "Orphan legacy attempt")
        adjustments_path = folder / "budget_adjustments.json"
        adjustments = {row["unit"]: row for row in load(adjustments_path)} if adjustments_path.exists() else {}
        subtotal = Decimal(0)
        for name, row in sorted(attempts.items()):
            amount = Decimal(str(row.get("budget_usd", row["reserved_usd"])))
            reserve = Decimal(str(row["reserved_usd"]))
            check(amount.is_finite() and 0 <= amount <= reserve + Decimal("1e-12"), "Invalid ledger value")
            receipt = (row.get("response", {}).get("data", {}).get("usage") or {}).get("cost") if row["service"] == "openrouter" else None
            if receipt is not None:
                check(abs(amount - Decimal(str(receipt))) < Decimal("1e-12"), "Ledger differs from receipt")
            if recent and directory != "data/modern":
                config = row["config"]
                text = row["request"]["messages"][0]["content"]
                expected_reserve = Decimal("1.05") * ((len(text.encode()) + 1024) * Decimal(str(config["rates"]["input"])) * Decimal("1.25") + config["max_output_tokens"] * Decimal(str(config["rates"]["output"])))
                check(abs(reserve - expected_reserve) < Decimal("1e-12"), "Follow-up reservation formula differs")
            if name in adjustments:
                body = row["response"]["data"]
                error = body.get("error", {})
                check(row["response"]["status"] == 429 and "free_tier" in error.get("message", "") and "limit: 0" in error.get("message", "") and not body.get("candidates") and not body.get("usageMetadata"), "Unjustified zero quota valuation")
                check(adjustments[name]["budget_usd"] == 0, "Unexpected adjustment")
                amount = Decimal(0)
            subtotal += amount
            costs.append({"source_attempt": str((folder / "attempts" / (name + ".json")).relative_to(ROOT)), "batch": directory,
                          "phase": row.get("phase", row.get("stage")), "service": row["service"],
                          "reported_usd": receipt, "conservative_usd": str(amount), "reserved_usd": str(reserve)})
        if "prior_global_conservative_usd" in manifest:
            check(abs(total - Decimal(str(manifest["prior_global_conservative_usd"]))) < Decimal("1e-12"), "Follow-up baseline omitted/doubled earlier expenditure")
        if directory == "data/frontier":
            admissions = load(folder / "admissions.json")
            for model in manifest["models"]:
                decision = admissions[model["id"]]
                check(decision["admitted"] and decision["setup_status"] == "valid", "Admission lacked complete setup")
                check(max(decision["forecast_end_usd"], decision["last_request_bound_usd"]) <= .98, "Admission forecast exceeds gate")
                main = [row for row in attempts.values() if row["phase"] == "main" and row["config"]["id"] == model["id"]]
                check(all(decision["at"] < row["started_at"] for row in main), "Admission followed main observations")
        if directory == "data/affordable_additions":
            check(total + Decimal(str(manifest["reserved_plan_bound_usd"])) <= Decimal(".98"), "Final additions lacked plan envelope")
        total += subtotal
        breakdown.append({"directory": directory, "http_records": len(attempts), "administrations": len(runs),
                          "run_phases": dict(Counter(r.get("phase", r.get("stage")) for r in runs)), "conservative_usd": str(subtotal)})
    check(total <= Decimal(".98"), "Cumulative operating ceiling exceeded")
    write_csv(OUT / "costs.csv", costs)
    report = {"scope": "Original 460-attempt comparison and its setup/retry/editorial requests; excludes the subsequent completion_pilot, whose cumulative accounting is in results/completion_pilot/progress.json", "conservative_ledger_usd": str(total),
              "authorized_usd": "1", "operating_ceiling_usd": ".98", "http_records": len(costs), "batches": breakdown,
              "invoices_verified": False, "unknown_cost_policy": "Retain full reservation; release only documented zero-free-quota denials"}
    write_json(OUT / "budget.json", report)
    return report
