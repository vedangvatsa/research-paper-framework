#!/usr/bin/env python3
"""Explain missing profiles and estimate an upper bound on technical-only repair.

No API calls, new ratings, changes to retained outcomes, or publication edits.
"""

import csv
import json
from decimal import Decimal

from api_support import ROOT, now, write_json
from analyze_results import write_csv
from overall_details import OUT, rows


def main():
    results = []
    for row in rows("coverage.csv"):
        planned, minimum, valid = (int(row[k]) for k in ("planned", "minimum_n", "valid_sets"))
        counts = {t: int(row[t]) for t in ("E", "A", "C", "ES", "I")}
        unusable = planned - valid
        absent = [t for t, n in counts.items() if n < minimum]
        blocked_even_if_unusable_were_complete = [t for t, n in counts.items() if n + unusable < minimum]
        results.append({"model_id": row["model_id"], "model": row["model"], "planned": planned,
                        "usable": valid, "unusable": unusable, "minimum_n": minimum,
                        "eligible_domains": int(row["eligible_traits"]), "below_threshold_domains": ";".join(absent),
                        "domains_still_below_threshold_after_idealized_technical_repair": ";".join(blocked_even_if_unusable_were_complete),
                        "incomplete_but_could_qualify_if_every_unusable_slot_were_fully_numeric": bool(absent) and not blocked_even_if_unusable_were_complete,
                        **counts})
    full = [r for r in results if r["eligible_domains"] == 5]
    partial = [r for r in results if 0 < r["eligible_domains"] < 5]
    none = [r for r in results if r["eligible_domains"] == 0]
    repairable = [r["model"] for r in results if r["incomplete_but_could_qualify_if_every_unusable_slot_were_fully_numeric"]]
    assert len(full) + len(partial) + len(none) == 55
    assert all(r["unusable"] >= 0 for r in results)
    budget = json.loads((OUT / "budget.json").read_text())
    spent = Decimal(budget["conservative_ledger_usd"])
    report = {"checked_at": now(), "main_tested": len(results), "complete_profiles": len(full),
              "partial_profiles": len(partial), "no_eligible_trait": len(none),
              "unusable_main_slots": sum(r["unusable"] for r in results),
              "technical_only_optimistic_additional_profiles": repairable,
              "incomplete_profiles_still_blocked_by_answer_applicability": len(partial) + len(none) - len(repairable),
              "interpretation": "Hypothetical upper bound only: replace each originally unusable slot with an all-numeric map while keeping valid maps and the original planned denominator fixed. No responses are actually replaced. A real fixed follow-up would retain all original outcomes, use its declared denominator, and cannot guarantee these gains.",
              "setup_only_diagnoses": {
                  "GLM 5.3 Flash": "Four setup settings: reasoning-disable request rejected (400); required-reasoning requests met 429 errors; one 1536-token request returned a truncated map; 4096-token setup ended in 429. Not a finding of global model unavailability.",
                  "Gemini 3.1 Pro": "Both setup HTTP attempts rejected with zero free-tier model quota (429 RESOURCE_EXHAUSTED); no generated answer.",
                  "Step 3.7 Flash": "Setup requests at 1536, 4096, and 8192 output tokens all ended with length truncation; final recorded content was absent. Internal token allocation is not established by that receipt."},
              "remaining_authorization_usd": str(Decimal(budget["authorized_usd"]) - spent),
              "remaining_operating_allowance_usd": str(Decimal(budget["operating_ceiling_usd"]) - spent),
              "followup_decisions_needed": ["Keep assistant-self/null-permitting measurement or add a separately labeled forced-choice/metaphorical condition", "Authorize an explicit additional collection budget before a broad follow-up"]}
    destination = ROOT / "planning/completion_followup"
    write_json(destination / "diagnosis.json", report)
    write_csv(destination / "model_diagnosis.csv", results)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
