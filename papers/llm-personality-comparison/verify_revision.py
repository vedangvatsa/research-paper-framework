#!/usr/bin/env python3
"""Independent full-data scoring audit and checks on the clean comparison panel."""

import csv
import hashlib
import json
import math
import re
import statistics
from collections import Counter

from api_support import ROOT, now, write_json
from collect import extract, load
from validated_recovery import recover
from scoring import validate
from test_study import KEYS


def read_csv(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))


def main():
    out = ROOT / "results/revision_v2"
    publication = ROOT / "archive/v2/publication_exports/results"
    summary = load(out / "summary.json")
    profiles = read_csv(out / "all_profiles.csv")
    comparison = read_csv(out / "comparison_profiles.csv")
    coverage = read_csv(out / "coverage.csv")
    independent, recovered, strict_preserved = {}, 0, 0
    slots, domain_count, status = 0, 0, Counter()
    for directory in (ROOT / "data", ROOT / "data/revision_v2"):
        manifest = load(directory / "frozen_manifest.json")
        models = {m["id"]: m for m in manifest["models"]}
        assert {p.stem for p in (directory / "runs").glob("main-*.json")} == {r["unit"] for r in manifest["schedule"]}
        for filename, expected in manifest["file_sha256"].items():
            path = directory / "protocol_at_freeze.md" if filename in ("research_protocol.md", "revision_protocol.md") else ROOT / filename
            assert hashlib.sha256(path.read_bytes()).hexdigest() == expected
        for entry in manifest["schedule"]:
            run = load(directory / "runs" / (entry["unit"] + ".json"))
            attempt = load(directory / "attempts" / (run["terminal_attempt_id"] + ".json"))
            assert attempt["request"] == models[entry["model_id"]]["payload"]
            assert len(run["attempt_ids"]) <= 2
            response = attempt.get("response", {})
            slots += 1
            ratings = None
            if response.get("status") == 200 and not response["data"].get("error"):
                text, finish, _, _ = extract(response, models[entry["model_id"]]["service"])
                parsed, strict = recover(text, finish), validate(text, finish)
                ratings = parsed["ratings"]
                recovered += parsed["recovered"]
                status[parsed["status"]] += 1
                if strict["status"] == "valid":
                    assert strict["ratings"] == ratings
                    strict_preserved += 1
            else:
                status[run["validation"]["status"]] += 1
            for trait, (positive, negative) in KEYS.items():
                target = independent.setdefault((entry["model_id"], trait), [])
                if ratings and all(type(ratings[str(i)]) is int for i in positive + negative):
                    total = 6 * len(negative) + sum(ratings[str(i)] for i in positive) - sum(ratings[str(i)] for i in negative)
                    target.append(total / 10)
                    domain_count += 1
    for row in profiles:
        values = independent[(row["model_id"], row["trait"])]
        assert int(row["n"]) == len(values)
        if values:
            assert math.isclose(float(row["mean"]), statistics.mean(values), abs_tol=1e-12)
        else:
            assert row["mean"] == ""
        if len(values) >= 2:
            assert math.isclose(float(row["sd"]), statistics.stdev(values), abs_tol=1e-12)
        else:
            assert row["sd"] == ""
    expected = {model for model, _ in independent if all(len(independent[(model, trait)]) >= 5 for trait in KEYS)}
    assert {row["model_id"] for row in comparison} == expected
    assert {row["model_id"] for row in coverage if row["included"] == "True"} == expected
    assert len(comparison) == 5 * len(expected)
    assert all(row["mean"] and row["sd"] and int(row["n"]) >= 5 for row in comparison)
    assert (publication / "model_profiles.csv").read_bytes() == (out / "comparison_profiles.csv").read_bytes()
    assert (publication / "profile_table.md").read_bytes() == (out / "comparison_table.md").read_bytes()
    assert (slots, recovered, strict_preserved, domain_count) == (390, 55, 296, 1274)
    assert dict(status) == summary["statuses"]
    assert len(expected) == summary["included_models"] == 18
    paper = (ROOT / "archive/v2/ipip50_comparison.md").read_text()
    table = (out / "comparison_table.md").read_text().strip()
    assert table in paper
    assert "NA" not in table
    assert "NA |" not in paper
    body, refs = paper.split("## References")
    cited = {int(n) for group in re.findall(r"\[(\d+(?:,\s*\d+)*)\]", body) for n in group.split(",")}
    listed = {int(n) for n in re.findall(r"^(\d+)\. ", refs, re.M)}
    assert cited == listed
    abstract = paper.split("## Abstract\n\n")[1].split("\n\n_**Keywords")[0]
    assert len(abstract.split()) < 250
    assert not any(c in paper for c in ("\u2014", "\u2013"))
    report = {"checked_at": now(), "main_administrations_verified": slots,
              "independent_domain_scores": domain_count, "all_model_domain_cells": len(profiles),
              "comparison_models": len(expected), "comparison_cells": len(comparison),
              "missing_comparison_cells": 0, "minimum_domain_n": 5,
              "strict_responses_preserved_exactly": strict_preserved, "format_only_recoveries": recovered,
              "table_matches_generated_artifact": True, "all_references_cited": True,
               "archived_result_aliases_match": True,
              "abstract_words": len(abstract.split()), "both_frozen_manifests_verified": True}
    write_json(out / "verification.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
