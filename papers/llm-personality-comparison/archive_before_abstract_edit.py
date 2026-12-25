#!/usr/bin/env python3
"""Preserve ALL-8 before the requested results-only abstract edit."""

import hashlib
import json
import shutil

from api_support import ROOT, now, write_json


def main():
    destination = ROOT / "archive/v14_pre_abstract_edit"
    marker = destination / "manifest.json"
    if marker.exists():
        for name, digest in json.loads(marker.read_text())["sha256"].items():
            assert hashlib.sha256((destination / name).read_bytes()).hexdigest() == digest
        return
    names = ["ipip50_comparison.md", "template.pdf", "template.tex", "template.log", "manuscript.html", "supplement.md", "supplement.html",
             "README.md", "FACT_CHECK.md", "DATA_DICTIONARY.md", "DRAFT_REVIEW.md", "CORRECTNESS_AUDIT.md", "SENTENCE_AUDIT.md", "MULTI_PEER_REVIEW.md",
             "overall_protocol.md", "release_version.py", "build_research_package.py", "generate_overall_supplement.py", "audit_multi_review.py", "audit_overall_paper.py",
             "results/overall/verification.json", "results/overall/claim_audit.json", "results/overall/multi_review.json", "results/overall/sentence_review.json",
             "results/current_manifest.json", "results/factcheck_all5/sources.json", "release/package_verification.json", "release/export_factcheck_ALL-8.json"]
    hashes = {}
    for name in names:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, target)
        hashes[name] = hashlib.sha256(target.read_bytes()).hexdigest()
    write_json(marker, {"archived_at": now(), "version": "ALL-8", "scope": "Before removing examples and untested-outcome commentary from the abstract", "sha256": hashes})
    print("Preserved ALL-8 before the abstract edit")


if __name__ == "__main__":
    main()
