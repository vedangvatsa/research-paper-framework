#!/usr/bin/env python3
"""Verify that the correction adds only the two explicit fifty-item maps."""

import csv
import hashlib
import json
from collections import Counter

from api_support import ROOT, now, write_json
from closing_brace_reader import read_unclosed_bare_map
from closing_brace_recovery import recover
from full_audit import check, response_text

BEFORE = ROOT / "archive/v9_pre_response_repair/results/overall"
AFTER = ROOT / "results/overall"
REPAIRED = {"main-m26-05", "main-m26-08"}


def load(path):
    return json.loads(path.read_text())


def rows(folder, name):
    with (folder / name).open() as stream:
        return list(csv.DictReader(stream))


def main():
    old = {(r["unit"], r["item"]): r for r in rows(BEFORE, "item_ratings.csv")}
    new = {(r["unit"], r["item"]): r for r in rows(AFTER, "item_ratings.csv")}
    check(set(old) == set(new), "Correction changed the planned item roster")
    for key in old:
        if key[0] not in REPAIRED:
            check(old[key] == new[key], "Correction changed an unrelated item record")
        else:
            check(old[key]["raw"] == "" and new[key]["raw"] in {str(i) for i in range(1, 6)}, "Unexpected recovered item")
    admins = {r["unit"]: r for r in rows(AFTER, "administrations.csv")}
    traces = []
    for unit in sorted(REPAIRED):
        source = ROOT / admins[unit]["source_attempt"]
        attempt = load(source)
        text, finish, _ = response_text(attempt)
        check(text == (BEFORE / "exclusion_audit" / (unit + ".txt")).read_text(), "Original returned text changed since the exclusion audit")
        direct = read_unclosed_bare_map(text, finish)
        recovered = recover(text, finish)
        check(direct == recovered["ratings"] and direct is not None and len(direct) == 50, "Recovered values are not directly present")
        check(finish == "stop" and not text.rstrip().endswith("}"), "Unexpected source finish/shape")
        check(all(new[(unit, key)]["raw"] == str(value) for key, value in direct.items()), "Export differs from original literal values")
        traces.append({"unit": unit, "source_attempt": str(source.relative_to(ROOT)), "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
                       "original_text_sha256": hashlib.sha256(text.encode()).hexdigest(), "operation": "Append one closing brace only", "explicit_ratings_preserved": 50})
    previous, current = load(BEFORE / "summary.json"), load(AFTER / "summary.json")
    check(current["main_attempts"] == previous["main_attempts"] == 460, "Attempt denominator changed")
    check(current["usable_sets"] - previous["usable_sets"] == 2 and current["numeric_ratings"] - previous["numeric_ratings"] == 100 and
          current["null_ratings"] == previous["null_ratings"] and current["complete_domain_scores"] - previous["complete_domain_scores"] == 10, "Correction totals differ")
    report = {"checked_at": now(), "repaired_units": traces, "unchanged_other_item_positions": sum(k[0] not in REPAIRED for k in old),
              "before_after": {name: {"before": previous[name], "after": current[name]} for name in
                  ("usable_sets", "numeric_ratings", "null_ratings", "format_recovered_sets", "complete_domain_scores", "reported_trait_estimates", "models_with_any_estimate", "complete_profiles", "complete_profile_pattern_count")},
              "raw_records_unchanged": True, "no_ratings_invented": True, "attempt_denominator": 460}
    write_json(AFTER / "response_repair_verification.json", report)
    lines = ["# Response-count correction, ALL-4", "", "The user requested an investigation of 420 usable responses from 460 attempts. Reading all forty exclusions found two complete Llama 3.2 1B item maps whose only omission was the final closing brace. All fifty item IDs and all fifty quoted ratings were already present, and both requests had a normal stop finish.", "",
             "A narrow offline wrapper now accepts that exact syntax case. An independent token reader reads the original values directly without closing the object. The raw records and frozen collection/parsing modules are unchanged. No missing value is filled, shifted, clamped, or inferred. The previous 420-response analysis remains archived.", "",
             "| Quantity | Before | Corrected |", "|---|---:|---:|"]
    for name, values in report["before_after"].items():
        lines.append(f'| {name} | {values["before"]} | {values["after"]} |')
    lines += ["", "The remaining 38 exclusions consist of 23 HTTP 429 rate-limit responses, one HTTP 503 service error, nine token-limited outputs, three Llama 3.2 1B replies missing item 2, one Llama reply with out-of-range values, and one interrupted request with no saved response. None supplies a complete unambiguous fifty-item answer map. They remain in the 460-attempt denominator.", "",
              "The correction gives Llama 3.2 1B enough complete domain assessments for a reportable profile. It is an additional exception to the common three-trait-above-Extraversion pattern. All affected means, SDs, coverage counts, panel summaries, pair comparisons, figures, and narrative numbers were recalculated.", "",
              "Evidence: `results/overall/exclusion_audit/report.json`, `response_repair_verification.json`, the two source-attempt paths in that report, and `closing_brace_recovery_protocol.md`. No new inference calls were made for this correction."]
    (ROOT / "RESPONSE_CORRECTION.md").write_text("\n".join(lines) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
