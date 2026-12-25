#!/usr/bin/env python3
"""Preserve the delivered ALL-4 text and evidence before scoped wording fixes."""

import hashlib
import json
import shutil

from api_support import ROOT, now, write_json


def main():
    folder = ROOT / "archive/v10_pre_factcheck_all5"
    marker = folder / "manifest.json"
    if marker.exists():
        for name, digest in json.loads(marker.read_text())["sha256"].items():
            assert hashlib.sha256((folder / name).read_bytes()).hexdigest() == digest
        return
    names = ["ipip50_comparison.md", "template.pdf", "template.tex", "supplement.md", "supplement.html", "manuscript.html",
             "README.md", "FACT_CHECK.md", "DATA_DICTIONARY.md", "DRAFT_REVIEW.md", "CORRECTNESS_AUDIT.md", "SENTENCE_AUDIT.md",
             "audit_overall_paper.py", "results/overall/verification.json", "results/overall/claim_audit.json", "results/current_manifest.json"]
    hashes = {}
    for name in names:
        target = folder / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, target)
        hashes[name] = hashlib.sha256(target.read_bytes()).hexdigest()
    write_json(marker, {"archived_at": now(), "scope": "ALL-4 text and evidence before the fresh full-publication fact audit", "sha256": hashes})


if __name__ == "__main__":
    main()
