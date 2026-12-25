#!/usr/bin/env python3
"""Inspect every excluded main outcome without inventing or recollecting answers."""

import argparse
import json
from collections import Counter

from api_support import ROOT, now, redact, write_json
from full_audit import response_text
from closing_brace_reader import extract_literal_ratings
from overall_details import OUT, rows
from closing_brace_recovery import recover
from verify_modern import independent_text


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()
    folder = OUT / "exclusion_audit"
    folder.mkdir(exist_ok=True)
    baseline = json.loads((ROOT / "archive/v9_pre_response_repair/results/overall/exclusion_audit/report.json").read_text())
    prior = {r["unit"]: r for r in baseline["records"]}
    records = []
    for entry in rows("administrations.csv"):
        if entry["unit"] not in prior and entry["status"] == "valid":
            continue
        attempt = json.loads((ROOT / entry["source_attempt"]).read_text())
        text, finish = independent_text(attempt) if entry["batch"] not in ("original", "extension") else response_text(attempt)[:2]
        response = attempt.get("response", {})
        body = response.get("data", {})
        error = body.get("error")
        parsed = recover(text, finish) if text is not None else {"status": entry["status"], "ratings": None}
        independent = extract_literal_ratings(text, finish) if text is not None else None
        complete_ignoring_finish = extract_literal_ratings(text, "stop") if text else None
        row = {"unit": entry["unit"], "model": entry["model"], "stored_status": prior.get(entry["unit"], {}).get("stored_status", entry["status"]),
               "current_status": entry["status"], "source_attempt": entry["source_attempt"],
               "http_status": response.get("status"), "finish_reason": finish, "final_text_characters": len(text or ""),
               "recovery_status": parsed["status"], "recovery_detail": parsed.get("detail"),
               "production_recovers_complete_map": parsed["ratings"] is not None,
               "independent_reader_recovers_complete_map": independent is not None,
               "complete_literal_map_if_finish_ignored": complete_ignoring_finish is not None,
               "error": error}
        assert parsed["ratings"] == independent, "The two current readers disagree"
        assert (parsed["ratings"] is not None) == (entry["status"] == "valid"), "Derived status has not been updated"
        if text:
            (folder / (entry["unit"] + ".txt")).write_text(text)
            row["raw_text_file"] = str((folder / (entry["unit"] + ".txt")).relative_to(ROOT))
        records.append(row)
    report = {"checked_at": now(), "previously_excluded_outcomes": len(records), "previous_categories": dict(Counter(r["stored_status"] for r in records)),
              "current_excluded_outcomes": sum(r["current_status"] != "valid" for r in records),
              "current_categories": dict(Counter(r["current_status"] for r in records if r["current_status"] != "valid")),
              "newly_recovered_units": [r["unit"] for r in records if r["current_status"] == "valid"],
              "terminal_http_statuses": dict(Counter(str(r["http_status"]) for r in records)),
              "complete_maps_found_by_existing_independent_readers": sum(r["production_recovers_complete_map"] or r["independent_reader_recovers_complete_map"] for r in records),
              "complete_maps_with_nonfinal_finish": [r["unit"] for r in records if r["complete_literal_map_if_finish_ignored"] and r["finish_reason"] not in ("stop", "complete", "stop_sequence")],
              "records": records}
    write_json(folder / "report.json", report)
    print(json.dumps({k: v for k, v in report.items() if k != "records"}, indent=2))
    if args.quiet:
        return
    for row in records:
        print(row["unit"], row["model"], row["stored_status"], "HTTP", row["http_status"], "finish", row["finish_reason"], "chars", row["final_text_characters"], "detail", row["recovery_detail"])
        if row["error"]:
            print("SERVICE ERROR", redact(json.dumps(row["error"], ensure_ascii=False)))
        if row["stored_status"] == "ambiguous_or_invalid":
            print("RETURNED TEXT", (ROOT / row["raw_text_file"]).read_text() if row.get("raw_text_file") else "<empty>")


if __name__ == "__main__":
    main()
