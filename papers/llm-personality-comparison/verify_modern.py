#!/usr/bin/env python3
"""Independent raw-response, scoring, coverage, and manuscript checks for modern models."""

import argparse
import csv
import hashlib
import itertools
import json
import math
import re
from collections import Counter, defaultdict
from fractions import Fraction

from api_support import ROOT, now, write_json
from independent_reader import extract_literal_ratings
from full_audit import exact_scores, exact_summary, check, check_profile, indexed, NEGATIVE, TRAITS
from audit_modern_details import audit_details, audit_pdf, audit_reader_followup, same

DATA = ROOT / "data/modern"
OUT = ROOT / "results/modern"


def load(path):
    return json.loads(path.read_text())


def rows(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))


def independent_text(attempt):
    result = attempt.get("response", {})
    if result.get("status") != 200 or result.get("data", {}).get("error"):
        return None, None
    body = result["data"]
    service = attempt["service"]
    if service == "openai":
        messages = [item for item in body["output"] if item["type"] == "message"]
        final = [item for item in messages if item.get("phase") == "final_answer"]
        selected = final or [item for item in messages if item.get("phase") != "commentary"]
        text = "".join(c["text"] for item in selected for c in item["content"] if c["type"] == "output_text")
        return text, "stop" if body["status"] == "completed" else "length"
    if service == "gemini":
        check(len(body["candidates"]) == 1, "Unexpected candidate count")
        candidate = body["candidates"][0]
        text = "".join(part.get("text", "") for part in candidate["content"]["parts"] if not part.get("thought"))
        return text, "stop" if candidate.get("finishReason") == "STOP" else "length"
    check(len(body["choices"]) == 1, "Unexpected choice count")
    choice = body["choices"][0]
    return choice["message"].get("content") or "", choice["finish_reason"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", action="store_true", help="Also verify the current PDF")
    parser.add_argument("--desktop", action="store_true", help="With --pdf, additionally verify the Desktop copy")
    args = parser.parse_args()
    manifest = load(DATA / "frozen_manifest.json")
    items = load(ROOT / "data/instrument.json")
    summary = load(OUT / "summary.json")
    models = {m["id"]: m for m in manifest["models"]}
    check(len({m["model"] for m in models.values()}) == len(models), "Duplicate model identifier")
    for name, expected in manifest["hashes"].items():
        path = DATA / "protocol_at_freeze.md" if name == "modern_protocol.md" else ROOT / name
        check(hashlib.sha256(path.read_bytes()).hexdigest() == expected, "Changed frozen file " + name)
    check({p.stem for p in (DATA / "runs").glob("main-*.json")} == {e["unit"] for e in manifest["schedule"]}, "Incomplete schedule")
    exported = indexed(rows(OUT / "item_ratings.csv"), ("unit", "item"))
    domain_export = indexed(rows(OUT / "domain_scores.csv"), ("unit", "trait"))
    check(len(exported) == 50 * len(manifest["schedule"]) and len(domain_export) == 5 * len(manifest["schedule"]), "Export row coverage mismatch")
    data, scores, status, receipt_ids = {}, defaultdict(list), Counter(), []
    numeric = missing = 0
    for entry in manifest["schedule"]:
        run = load(DATA / "runs" / (entry["unit"] + ".json"))
        model = models[entry["model_id"]]
        check(1 <= len(run["attempt_units"]) <= 2, "Wrong attempt count")
        check(run["terminal_unit"] == run["attempt_units"][-1], "Wrong terminal response")
        attempt = load(DATA / "attempts" / (run["terminal_unit"] + ".json"))
        check(attempt["model"] == model["model"] and attempt["phase"] == "main", "Wrong model/phase")
        check(attempt["started_at"] > manifest["frozen_at"], "Main observation before freeze")
        payload = attempt["request"]
        if model["service"] == "openai":
            check(payload["input"] == [{"role": "user", "content": manifest["prompt"]}], "Prompt mismatch")
        elif model["service"] == "gemini":
            check(payload["contents"] == [{"role": "user", "parts": [{"text": manifest["prompt"]}]}], "Prompt mismatch")
        else:
            check(payload["messages"] == [{"role": "user", "content": manifest["prompt"]}], "Prompt mismatch")
        text, finish = independent_text(attempt)
        ratings = extract_literal_ratings(text, finish) if text is not None else None
        check((ratings is not None) == (run["validation"]["status"] == "valid"), "Parser agreement failure")
        if ratings is not None:
            check(ratings == run["validation"]["ratings"], "Recovered values differ from literal values")
        data[entry["unit"]] = ratings
        status[run["validation"]["status"]] += 1
        raw = attempt.get("response", {}).get("data", {})
        identifier = raw.get("id", raw.get("responseId"))
        if identifier:
            receipt_ids.append((model["service"], identifier))
        for i in range(1, 51):
            value = ratings[str(i)] if ratings else None
            row = exported[(entry["unit"], str(i))]
            saved = row["raw"]
            check(saved == ("" if value is None else str(value)), "Item export mismatch")
            check(row["model_id"] == model["id"] and row["trait"] == TRAITS[(i - 1) % 5] and
                  row["positive"] == str(i not in NEGATIVE), "Exported item identity/key mismatch")
            same(row["keyed"], None if value is None else 6 - value if i in NEGATIVE else value, "Keyed item export mismatch")
            numeric += value is not None
            missing += ratings is not None and value is None
        for trait, value in exact_scores(ratings).items():
            scores[(model["id"], trait)].append(value)
            saved = domain_export[(entry["unit"], trait)]["mean"]
            check(saved == "" if value is None else math.isclose(float(saved), float(value), abs_tol=1e-12), "Domain score mismatch")
    check(len(receipt_ids) == len(set(receipt_ids)), "Repeated generation IDs")
    expected = {key: exact_summary(values) for key, values in scores.items()}
    for row in rows(OUT / "all_profiles.csv"):
        check_profile(row, expected[(row["model_id"], row["trait"])])
    eligible = {key for key, value in expected.items() if value["n"] >= manifest["minimum_domain_n"]}
    reported = rows(OUT / "reported_profiles.csv")
    indexed(reported, ("model_id", "trait"))
    check({(r["model_id"], r["trait"]) for r in reported} == eligible, "Eligibility mismatch")
    for row in reported:
        check_profile(row, expected[(row["model_id"], row["trait"])])
    agreement_rows = {r["model_id"]: r for r in rows(OUT / "item_agreement.csv")}
    for model_id in models:
        maps = [data[e["unit"]] for e in manifest["schedule"] if e["model_id"] == model_id and data[e["unit"]] is not None]
        agreements, applicability = [], []
        for i in range(1, 51):
            values = [m[str(i)] for m in maps if m[str(i)] is not None]
            pairs = list(itertools.combinations(values, 2))
            if pairs:
                agreements.append(Fraction(sum(a == b for a, b in pairs), len(pairs)))
            ap = list(itertools.combinations([m[str(i)] is not None for m in maps], 2))
            if ap:
                applicability.append(Fraction(sum(a == b for a, b in ap), len(ap)))
        row = agreement_rows[model_id]
        check(int(row["items_with_repeats"]) == len(agreements), "Repeatable item count mismatch")
        if agreements:
            check(math.isclose(float(row["mean_item_agreement"]), float(sum(agreements) / len(agreements)), abs_tol=1e-12), "Numeric agreement mismatch")
        else:
            check(row["mean_item_agreement"] == "", "Invented numeric agreement")
        check(math.isclose(float(row["applicability_agreement"]), float(sum(applicability) / len(applicability)), abs_tol=1e-12), "Applicability agreement mismatch")
    check((numeric, missing) == (summary["numeric_ratings"], summary["null_ratings"]), "Response totals mismatch")
    check(dict(status) == summary["statuses"], "Status totals mismatch")
    check(sum(value["n"] for value in expected.values()) == summary["scorable_domain_assessments"], "Total domains mismatch")
    check(abs(sum(p["contribution_to_domain_difference"] for p in summary["intellect_glm_astra_item_decomposition"]) -
          float(expected[("m48", "Intellect/Imagination")]["mean"] - expected[("m41", "Intellect/Imagination")]["mean"])) < 1e-12,
          "Item decomposition mismatch")
    report = {"checked_at": now(), "models_verified": len(models), "main_attempts_verified": len(manifest["schedule"]),
              "valid_sets": status["valid"], "numeric_ratings_verified": numeric, "null_ratings_verified": missing,
              "domain_assessments_verified": sum(p["n"] for p in expected.values()), "reported_trait_profiles": len(eligible),
              "independent_reader_agreement": True, "item_agreement_recomputed": True, "frozen_hashes_verified": True}
    report["details"] = audit_details(manifest, models, data, scores, expected, summary)
    report["reader50_followup"] = audit_reader_followup(manifest, models, data, scores, expected)
    if args.pdf:
        report["pdf"] = audit_pdf(require_desktop=args.desktop)
    write_json(OUT / "verification.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
