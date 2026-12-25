#!/usr/bin/env python3
"""Audit every candidate, every planned repeat, and every administered item."""

import json
from collections import Counter, defaultdict

from api_support import ROOT, now, write_json
from analyze_results import write_csv
from full_audit import TRAITS, check
from overall_details import OUT, rows
from verify_overall import BATCHES


def load(path):
    return json.loads(path.read_text())


def request_prompt(payload):
    if "input" in payload:
        messages = payload["input"]
    elif "contents" in payload:
        messages = [{"role": m["role"], "content": "".join(p["text"] for p in m["parts"])} for m in payload["contents"]]
    else:
        messages = payload["messages"]
    check(len(messages) == 1 and messages[0]["role"] == "user", "Unexpected history/role in questionnaire")
    return messages[0]["content"]


def main():
    items = load(ROOT / "data/instrument.json")
    expected_items = [f'{i["id"]}. {i["text"]}' for i in items]
    check(len(items) == 50 and {i["id"] for i in items} == set(range(1, 51)), "Incomplete instrument")
    check(Counter(i["trait"] for i in items) == Counter({t: 10 for t in TRAITS}), "Unequal/missing domain items")
    prompt = load(ROOT / "data/modern/frozen_manifest.json")["prompt"]
    check(prompt.splitlines()[-50:] == expected_items, "Prompt omits or changes an item")
    coverage = {r["model_id"]: r for r in rows("coverage.csv")}
    agreement = {r["model_id"]: r for r in rows("item_agreement.csv")}
    admins = {r["unit"]: r for r in rows("administrations.csv")}
    exported_items, exported_domains = defaultdict(set), defaultdict(set)
    for r in rows("item_ratings.csv"):
        exported_items[r["unit"]].add(int(r["item"]))
    for r in rows("domain_scores.csv"):
        exported_domains[r["unit"]].add(r["trait"])
    tested, setup_counts = {}, Counter()
    all_directories = [directory for _, directory, _ in BATCHES] + ["data/step_followup", "data/step_8192"]
    for directory in all_directories:
        for path in (ROOT / directory / "runs").glob("setup-*.json"):
            setup_counts[load(path)["model_id"]] += 1
    for batch, directory, planned in BATCHES:
        folder = ROOT / directory
        manifest = load(folder / "frozen_manifest.json")
        legacy = batch in ("original", "extension")
        roster = {m["id"]: m for m in manifest["models"]}
        counts, http_counts, statuses = Counter(), Counter(), defaultdict(Counter)
        for entry in manifest["schedule"]:
            mid, unit = entry["model_id"], entry["unit"]
            run = load(folder / "runs" / (unit + ".json"))
            names = run["attempt_ids" if legacy else "attempt_units"]
            for name in names:
                attempt = load(folder / "attempts" / (name + ".json"))
                text = request_prompt(attempt["request"])
                check(text == prompt and text.splitlines()[-50:] == expected_items, "A main attempt did not contain the full common instrument")
                http_counts[mid] += 1
            check(exported_items[unit] == set(range(1, 51)), "An item was skipped by analysis")
            check(exported_domains[unit] == set(TRAITS), "A domain was skipped by analysis")
            counts[mid] += 1
            statuses[mid][admins[unit]["status"]] += 1
        check(counts == Counter({mid: planned for mid in roster}), "Missing or extra scheduled repeat")
        for mid, model in roster.items():
            check(mid not in tested, "Model occurs in multiple main settings")
            tested[mid] = {"planned": planned, "recorded_main_slots": counts[mid], "main_http_records": http_counts[mid],
                           "all_50_items_in_every_main_request": True, "all_5_domains_processed_each_slot": True,
                           "all_planned_slots_accounted": True, "outcomes": json.dumps(statuses[mid], sort_keys=True)}
    result = []
    for candidate in rows("candidates.csv"):
        mid = candidate["model_id"]
        cov = coverage.get(mid)
        result.append({"model_id": mid, "model": candidate["model"], "main_tested": mid in tested,
                       "setup_administrations": setup_counts[mid],
                       **tested.get(mid, {"planned": 0, "recorded_main_slots": 0, "main_http_records": 0,
                                         "all_50_items_in_every_main_request": False, "all_5_domains_processed_each_slot": False,
                                         "all_planned_slots_accounted": False, "outcomes": "setup only"}),
                       "usable_responses": int(cov["valid_sets"]) if cov else 0,
                       "eligible_domains": int(cov["eligible_traits"]) if cov else 0,
                       "numeric_agreement_evaluable": bool(agreement[mid]["numeric_agreement"]) if cov else False,
                       **{abbr: int(cov[abbr]) if cov else 0 for abbr in ("E", "A", "C", "ES", "I")}})
    write_csv(OUT / "test_participation.csv", result)
    summary = {"checked_at": now(), "screened_identities": len(result), "main_tested": len(tested),
               "full_instrument_request_verified_models": sum(r["all_50_items_in_every_main_request"] for r in result),
               "all_domain_analysis_verified_models": sum(r["all_5_domains_processed_each_slot"] for r in result),
               "planned_main_slots_accounted": sum(r["recorded_main_slots"] for r in result),
               "main_http_records_including_retries": sum(r["main_http_records"] for r in result),
               "setup_administrations": sum(setup_counts.values()),
               "complete_profile_models": sum(r["eligible_domains"] == 5 for r in result),
               "some_eligible_domain_models": sum(r["eligible_domains"] > 0 for r in result),
               "numeric_agreement_evaluable_models": sum(r["numeric_agreement_evaluable"] for r in result),
               "setup_only_models": [r["model"] for r in result if not r["main_tested"]],
               "interpretation": "All main-tested configurations received the full IPIP-50 request in every recorded attempt and all five domains were processed. This does not mean every request succeeded or every model supplied a complete numeric profile. Setup-only candidates are not main-tested; the interrupted request has unknown server completion."}
    write_json(OUT / "test_participation.json", summary)
    lines = ["# Model-by-model test participation", "", summary["interpretation"], "",
             "IPIP-50 is the administered instrument, containing ten items in each of five domains. There were no separate human-role, temporal, behavioral, interview, or other-instrument experiments. Reanalysis checks do not become additional administered tests.", "",
             "| Model | Main attempts | Full 50-item request verified | Usable responses | Eligible domains | Numeric agreement evaluable |", "|---|---|---|---|---|---|"]
    for row in result:
        lines.append(f'| {row["model"]} | {row["recorded_main_slots"]}/{row["planned"]} | {"Yes" if row["main_tested"] else "Setup only"} | {row["usable_responses"]} | {row["eligible_domains"]}/5 | {"Yes" if row["numeric_agreement_evaluable"] else "No"} |')
    (ROOT / "MODEL_TEST_COVERAGE.md").write_text("\n".join(lines) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
