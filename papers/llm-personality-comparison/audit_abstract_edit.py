#!/usr/bin/env python3
"""Check the requested abstract-only edit and preserve its exact reading record."""

import argparse
import hashlib
import json

from api_support import ROOT, now, write_json
from full_audit import check

BASE = ROOT / "archive/v14_pre_abstract_edit"
OUT = ROOT / "results/overall/abstract_edit.json"


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def split(text):
    header, rest = text.split("## Abstract\n\n", 1)
    abstract, body = rest.split("\n\n_**Keywords", 1)
    return header, abstract, body


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--record-review", action="store_true")
    args = parser.parse_args()
    before = (BASE / "ipip50_comparison.md").read_text()
    paper = (ROOT / "ipip50_comparison.md").read_text()
    archive = json.loads((BASE / "manifest.json").read_text())
    check(digest(before) == archive["sha256"]["ipip50_comparison.md"], "Abstract baseline changed")
    old_header, old_abstract, old_body = split(before)
    header, abstract, body = split(paper)
    check(header == old_header and body == old_body, "The requested abstract-only edit changed other manuscript text")
    check(all(word not in abstract.lower() for word in ("for example", "claude", "sonnet", "untested", "behavior", "460", "422", "invalid", "numeric rating")), "Example, processing detail, or untested-outcome commentary remains in abstract")
    check(all(text in abstract for text in ("55", "Twenty of the 22 complete profiles", "IPIP-50", "while others reversed", "Missing answers restricted trait coverage")), "Abstract lost its measured findings")
    summary = json.loads((ROOT / "results/overall/summary.json").read_text())
    check((summary["main_configurations"], summary["complete_profiles"], summary["complete_profile_pattern_count"]) == (55, 22, 20), "Abstract headline findings differ")
    check(len(abstract.split()) < len(old_abstract.split()), "Abstract was not shortened")
    if args.record_review:
        write_json(OUT, {"reviewed_at": now(), "review_type": "Agent reading of an author-requested abstract edit; not a new peer review",
                         "before_sha256": digest(before), "manuscript_sha256": digest(paper),
                         "before_abstract_words": len(old_abstract.split()), "abstract_words": len(abstract.split()),
                         "body_and_references_unchanged": True, "abstract": abstract,
                         "evidence": "55-configuration study, 20/22 complete-profile pattern, recorded subset reversals, and trait-coverage results; examples and untested-outcome commentary removed from the abstract"})
    record = json.loads(OUT.read_text())
    check(record["before_sha256"] == digest(before) and record["manuscript_sha256"] == digest(paper), "Abstract reading is stale")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
