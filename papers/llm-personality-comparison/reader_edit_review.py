#!/usr/bin/env python3
"""Preserve the pre-edit paper and check the reader-focused revision."""

import argparse
import hashlib
import json
import re
import shutil

from api_support import ROOT, now, write_json

ARCHIVE = ROOT / "archive/v5_pre_reader_edit"


def word_count(text):
    return len(text.split("## References")[0].split())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot", action="store_true")
    args = parser.parse_args()
    if args.snapshot:
        marker = ARCHIVE / "manifest.json"
        if marker.exists():
            raise SystemExit("Reader-edit snapshot already exists; preserving it")
        files = ["ipip50_comparison.md", "template.pdf", "template.tex", "build_tex.py", "README.md",
                 "DRAFT_REVIEW.md", "CORRECTNESS_AUDIT.md", "FACT_CHECK.md", "DATA_DICTIONARY.md",
                 "supplement.md", "supplement.html", "manuscript.html", "release_version.py",
                 "results/modern/verification.json", "results/modern/reported_profiles.csv",
                 "results/factcheck/record_claims.json", "release/package_verification.json"]
        hashes = {}
        for name in files:
            destination = ARCHIVE / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, destination)
            hashes[name] = hashlib.sha256(destination.read_bytes()).hexdigest()
        write_json(marker, {"archived_at": now(), "version": "FC-1 before reader edit", "sha256": hashes})
        print("Preserved the fact-checked manuscript before reader editing")
        return
    before = (ARCHIVE / "ipip50_comparison.md").read_text()
    after = (ROOT / "ipip50_comparison.md").read_text()
    body = after.split("## References")[0]
    for phrase in ("Please complete the following", "Return only a JSON", "post-review", "reader critiques",
                   "Companion package FC-1", "persistent identifier", "omit credentials", "booleans",
                   "recognizable generations", "independently verified model weights"):
        assert phrase.casefold() not in body.casefold(), "Editorial/process leakage: " + phrase
    assert (ROOT / "results/modern/reported_profiles.csv").read_bytes() == (ARCHIVE / "results/modern/reported_profiles.csv").read_bytes()
    assert after.split("## References", 1)[1] == before.split("## References", 1)[1], "Reference list changed"
    assert word_count(after) < word_count(before)
    report = {"checked_at": now(), "before_words_excluding_references": word_count(before),
              "after_words_excluding_references": word_count(after),
              "reduction_percent": round(100 * (1 - word_count(after) / word_count(before)), 1),
              "primary_profiles_unchanged": True, "reference_list_unchanged": True,
              "editorial_leakage_scan_passed": True,
              "manuscript_sha256": hashlib.sha256(after.encode()).hexdigest()}
    write_json(ROOT / "results/reader_edit.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
