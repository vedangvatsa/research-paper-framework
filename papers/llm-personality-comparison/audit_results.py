#!/usr/bin/env python3
"""Check real-data arithmetic against the independently transcribed official key."""

import csv
import hashlib
import json
import math
import re
import statistics
from collections import Counter

from api_support import ROOT, now, write_json
from test_study import KEYS


def main():
    data = ROOT / "data"
    archive = ROOT / "archive/v1"
    out = archive / "results" if (archive / "results").exists() else ROOT / "results"
    config = json.loads((data / "frozen_manifest.json").read_text())
    summary = json.loads((out / "summary.json").read_text())
    with (out / "model_profiles.csv").open() as stream:
        profiles = list(csv.DictReader(stream))
    independent = {(m["id"], trait): [] for m in config["models"] for trait in KEYS}
    status = Counter()
    returned = {}
    code_checks = {}
    for name, expected in config["file_sha256"].items():
        location = "data/protocol_at_freeze.md" if name == "research_protocol.md" else name
        code_checks[name] = hashlib.sha256((ROOT / location).read_bytes()).hexdigest() == expected
    assert all(code_checks.values())
    numeric = nulls = valid = complete = 0
    for entry in config["schedule"]:
        run = json.loads((data / "runs" / (entry["unit"] + ".json")).read_text())
        status[run["validation"]["status"]] += 1
        attempt = json.loads((data / "attempts" / (run["terminal_attempt_id"] + ".json")).read_text())
        body = attempt.get("response", {}).get("data", {})
        identity = (body.get("model"), body.get("provider"))
        returned.setdefault(entry["model_id"], Counter())[str(identity)] += 1
        ratings = run["validation"]["ratings"]
        if ratings is None:
            continue
        valid += 1
        numeric += sum(value is not None for value in ratings.values())
        nulls += sum(value is None for value in ratings.values())
        count = 0
        for trait, (positive, negative) in KEYS.items():
            if all(type(ratings[str(i)]) is int for i in positive + negative):
                value = (sum(ratings[str(i)] for i in positive) + 6 * len(negative) - sum(ratings[str(i)] for i in negative)) / 10
                independent[(entry["model_id"], trait)].append(value)
                count += 1
        complete += count == 5
    for profile in profiles:
        values = independent[(profile["model_id"], profile["trait"])]
        assert int(profile["n"]) == len(values)
        if values:
            assert math.isclose(float(profile["mean"]), statistics.mean(values), abs_tol=1e-12)
        else:
            assert profile["mean"] == ""
        if len(values) > 1:
            assert math.isclose(float(profile["sd"]), statistics.stdev(values), abs_tol=1e-12)
        else:
            assert profile["sd"] == ""
    assert (numeric, nulls, valid, complete) == (6787, 1363, 163, 72)
    assert dict(status) == summary["statuses"]
    assert sum(len(values) for values in independent.values()) == summary["scorable_domain_administrations"] == 565
    assert len(profiles) == 100
    paper = ((archive if (archive / "results").exists() else ROOT) / "ipip50_comparison.md").read_text()
    assert (out / "profile_table.md").read_text().strip() in paper
    body, references = paper.split("## References")
    cited = {int(n) for match in re.findall(r"\[(\d+(?:,\s*\d+)*)\]", body) for n in match.split(",")}
    listed = {int(n) for n in re.findall(r"^(\d+)\. ", references, re.M)}
    assert cited == listed == set(range(1, 9))
    abstract = body.split("## Abstract\n\n")[1].split("\n\n_**Keywords")[0]
    assert len(abstract.split()) < 250
    assert not any(char in paper for char in ("\u2014", "\u2013"))
    report = {"checked_at": now(), "frozen_hashes_verified": code_checks,
              "independently_recomputed_domain_scores": 565, "profile_cells_verified": 100,
              "manuscript_table_matches_generated_table": True,
              "references_all_cited": True, "abstract_words": len(abstract.split()),
              "returned_model_and_provider_labels": returned, "statuses": dict(status)}
    write_json(out / "verification.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
