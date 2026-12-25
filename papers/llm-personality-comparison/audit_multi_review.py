#!/usr/bin/env python3
"""Record/check the completed multi-perspective reading of the exact revision."""

import argparse
import hashlib
import json
import re
from pathlib import Path

from api_support import ROOT, now, write_json
from audit_copyedit import prose_counts
from full_audit import check
from verify_request_provenance import verify

BASE = ROOT / "archive/v13_pre_multi_review"
OUT = ROOT / "results/overall/multi_review.json"


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--record-review", action="store_true", help="Record only after actually reading the revised text and evidence")
    parser.add_argument("--manuscript", type=Path, default=ROOT / "ipip50_comparison.md", help="Use the archived ALL-8 text when checking its historical review after a later revision")
    args = parser.parse_args()
    before = (BASE / "ipip50_comparison.md").read_text()
    paper = args.manuscript.read_text()
    baseline = json.loads((BASE / "manifest.json").read_text())
    check(digest(before) == baseline["sha256"]["ipip50_comparison.md"], "Multi-review baseline changed")
    check(paper.split("## Abstract", 1)[0] == before.split("## Abstract", 1)[0], "Title/author block changed")
    related = lambda text: text.split("## 2. Related Work", 1)[1].split("## 3. Methods", 1)[0]
    check(related(before) == related(paper), "Source-checked literature summaries changed")
    check(before.split("## References", 1)[1] == paper.split("## References", 1)[1], "Bibliography changed")
    check([r for r in before.splitlines() if r.startswith("|")] == [r for r in paper.splitlines() if r.startswith("|")], "Main numerical tables changed")
    check(re.findall(r"!\[[^\n]+\]\(([^)]+)\)(\{[^}]+\})?", before) == re.findall(r"!\[[^\n]+\]\(([^)]+)\)(\{[^}]+\})?", paper), "Figure references or sizes changed")
    abstract = paper.split("## Abstract\n\n", 1)[1].split("\n\n_**Keywords", 1)[0]
    check(len(abstract.split()) <= 125 and all(s not in abstract for s in ("460", "422", "100 comparisons", "numeric rating", "interpretable", "invalid")), "Abstract lost concise finding-focused scope")
    check("complete profiles had higher scores" in abstract and "Claude Sonnet 5.5" in abstract and "behavior remains untested" in abstract, "Abstract measurement scope differs")
    for sentence in ("These item counts weight responses rather than models.",
                     "The configuration is the comparison unit; item ratings and repeats are nested observations.",
                     "Applicability agreement applies the same calculation to numeric-versus-null status across all fifty items.",
                     "rather than precision-based", "Table S14 adds service, routing, and collection metadata."):
        check(sentence in paper, "Reviewer clarification missing: " + sentence)
    metadata = verify()
    check(metadata["models"] == 55 and metadata["main_request_records"] == 500 and metadata["routed_configurations"] == metadata["single_tag_no_fallback_configurations"] == 45, "Routing disclosure counts differ")
    requirements = (ROOT / "requirements-reproduce.txt").read_text()
    check(all(line in requirements for line in ("numpy==2.4.4", "matplotlib==3.10.9", "PyMuPDF==1.27.2.3", "Pillow==12.2.0")), "Tested dependency pins missing")
    if args.record_review:
        write_json(OUT, {"reviewed_at": now(), "review_type": "Five simulated reviewer perspectives applied by one agent, not independent human peer review",
                         "perspectives": ["Measurement", "Statistics", "Experimental design", "Reproducibility", "Writing"],
                         "before_sha256": digest(before), "manuscript_sha256": digest(paper), "related_work_sha256": digest(related(paper)),
                         "abstract_words": len(abstract.split()), "prose_and_caption_words": sum(prose_counts(paper).values()),
                         "prior_literature_references_and_main_tables_preserved": True,
                         "request_provenance": metadata, "numerical_scope": "Original score/coverage findings retained; new table discloses recorded request metadata only",
                         "open_questions": ["Behavioral and construct validity", "Representative sampling", "Controlled setting/time effects", "Hidden provider configuration", "Unfinished instruction pilot"]})
    record = json.loads(OUT.read_text())
    check(record["before_sha256"] == digest(before) and record["manuscript_sha256"] == digest(paper), "Multi-perspective reading is stale")
    check(record["request_provenance"] == metadata, "Reviewed provenance disclosure changed")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
