#!/usr/bin/env python3
"""Preserve the preceding publication and publish unambiguous overall aliases."""

import argparse
import hashlib
import json
import shutil

from api_support import ROOT, now, write_json

OUT = ROOT / "results/overall"
ALIASES = {"model_profiles.csv": "reported_profiles.csv", "profile_table.md": "trait_score_table.md",
           "administrations.csv": "administrations.csv", "item_ratings.csv": "item_ratings.csv",
           "domain_scores.csv": "domain_scores.csv", "summary.json": "summary.json", "verification.json": "verification.json",
           "coverage.csv": "coverage.csv", "model_configurations.csv": "model_configurations.csv",
           "excluded_models.csv": "excluded_models.csv", "unreported_traits.csv": "unreported_traits.csv", "costs.csv": "costs.csv"}
ARCHIVE = ROOT / "archive/v6_pre_overall"


def archive_previous():
    marker = ARCHIVE / "manifest.json"
    if marker.exists():
        record = json.loads(marker.read_text())
        for name, digest in record["sha256"].items():
            assert hashlib.sha256((ARCHIVE / name).read_bytes()).hexdigest() == digest
        return
    current = json.loads((ROOT / "results/current_manifest.json").read_text())
    assert current["cohort"] == "modern"
    names = ["ipip50_comparison.md", "template.pdf", "template.tex", "template.log", "manuscript.html", "supplement.html", "supplement.md",
             "README.md", "DATA_DICTIONARY.md", "FACT_CHECK.md", "DRAFT_REVIEW.md", "CORRECTNESS_AUDIT.md", "release_version.py",
             "generate_supplement.py", "build_research_package.py", "build_tex.py", "results/current_manifest.json", "results/BUDGET_NOTES.md"]
    names += ["results/" + name for name in current["aliases"]]
    digests = {}
    for name in names:
        source, target = ROOT / name, ARCHIVE / name
        if source.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
            digests[name] = hashlib.sha256(target.read_bytes()).hexdigest()
    write_json(marker, {"archived_at": now(), "scope": "Pre-overall working reader edit and preceding modern aliases; intermediate PDF is not a final release", "sha256": digests})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive-only", action="store_true")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    archive_previous()
    if args.archive_only:
        print("Preserved pre-overall manuscript, supporting documents, and aliases")
        return
    if args.verify:
        record = json.loads((ROOT / "results/current_manifest.json").read_text())
        assert record["cohort"] == "overall" and record["aliases"] == ALIASES
        for alias, name in ALIASES.items():
            value = (ROOT / "results" / alias).read_bytes()
            assert value == (OUT / name).read_bytes(), alias
            assert hashlib.sha256(value).hexdigest() == record["sha256"][alias], alias
        print(f"Verified all {len(ALIASES)} overall publication aliases")
        return
    digests = {}
    for alias, name in ALIASES.items():
        target = ROOT / "results" / alias
        shutil.copy2(OUT / name, target)
        digests[alias] = hashlib.sha256(target.read_bytes()).hexdigest()
    write_json(ROOT / "results/current_manifest.json", {"published_at": now(), "cohort": "overall", "source_directory": "results/overall", "aliases": ALIASES, "sha256": digests})
    print("Published complete-study aliases; preceding publications preserved")


if __name__ == "__main__":
    main()
