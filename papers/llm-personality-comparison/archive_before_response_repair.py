#!/usr/bin/env python3
"""Preserve the preceding 420-response analysis before the documented correction."""

import hashlib
import json
import shutil

from api_support import ROOT, now, write_json


def main():
    folder = ROOT / "archive/v9_pre_response_repair"
    marker = folder / "manifest.json"
    if marker.exists():
        for name, digest in json.loads(marker.read_text())["sha256"].items():
            assert hashlib.sha256((folder / name).read_bytes()).hexdigest() == digest
        return
    names = ["ipip50_comparison.md", "template.pdf", "template.tex", "README.md", "FACT_CHECK.md", "DATA_DICTIONARY.md",
             "DRAFT_REVIEW.md", "CORRECTNESS_AUDIT.md", "SENTENCE_AUDIT.md", "supplement.md", "supplement.html", "manuscript.html",
             "analyze_overall.py", "verify_overall.py", "overall_details.py", "deeper_analysis.py", "verify_deeper_analysis.py",
             "audit_overall_paper.py", "generate_overall_supplement.py", "results/current_manifest.json"]
    names += [str(p.relative_to(ROOT)) for p in (ROOT / "results/overall").rglob("*") if p.is_file()]
    hashes = {}
    for name in names:
        target = folder / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, target)
        hashes[name] = hashlib.sha256(target.read_bytes()).hexdigest()
    write_json(marker, {"archived_at": now(), "scope": "420-response analysis before missing-final-brace correction; working Markdown already has the requested author-link edit, while the preceding delivered ALL-3 ZIP remains the consistent published snapshot", "sha256": hashes})
    print("Preserved the previous analysis and all forty exclusion-audit records")


if __name__ == "__main__":
    main()
