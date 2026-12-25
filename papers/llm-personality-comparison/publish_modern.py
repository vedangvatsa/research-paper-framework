#!/usr/bin/env python3
"""Publish current data aliases, preserving the preceding publication exports."""

import argparse
import hashlib
import json
import shutil

from api_support import ROOT, now, write_json
from analyze_results import write_csv

OUT = ROOT / "results/modern"
ALIASES = {"model_profiles.csv": "reported_profiles.csv", "profile_table.md": "trait_score_table.md",
           "administrations.csv": "assessments.csv", "item_ratings.csv": "item_ratings.csv",
           "domain_scores.csv": "domain_scores.csv", "summary.json": "summary.json",
           "verification.json": "verification.json", "coverage.csv": "coverage.csv",
           "model_configurations.csv": "model_configurations.csv", "excluded_models.csv": "excluded_models.csv",
           "unreported_traits.csv": "unreported_traits.csv", "costs.csv": "costs.csv"}


def load(path):
    return json.loads(path.read_text())


def archive_legacy():
    destination = ROOT / "archive/v2/publication_exports"
    marker = destination / "manifest.json"
    if marker.exists():
        for name, digest in load(marker)["sha256"].items():
            assert hashlib.sha256((destination / name).read_bytes()).hexdigest() == digest
        return
    assert not (ROOT / "results/current_manifest.json").exists(), "Cannot archive modern exports as historical"
    files = ["README.md", "DRAFT_REVIEW.md", "CORRECTNESS_AUDIT.md", "MODERN_MODEL_REVISION.md", "results/BUDGET_NOTES.md"]
    files += ["results/" + name for name in ALIASES if (ROOT / "results" / name).exists()]
    hashes = {}
    for name in files:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, target)
        hashes[name] = hashlib.sha256(target.read_bytes()).hexdigest()
    write_json(marker, {"archived_at": now(), "scope": "Pre-modern publication aliases and companion documents", "sha256": hashes})


def publication_tables():
    import csv
    manifest = load(ROOT / "data/modern/frozen_manifest.json")
    candidates = load(ROOT / "data/modern/candidates.json")["models"]
    with (OUT / "coverage.csv").open() as stream:
        coverage = {row["model_id"]: row for row in csv.DictReader(stream)}
    with (OUT / "all_profiles.csv").open() as stream:
        profiles = list(csv.DictReader(stream))
    tested = {model["id"] for model in manifest["models"]}
    configurations = []
    for model in candidates:
        cov = coverage.get(model["id"], {})
        eligible = sum(row["eligible"] == "True" for row in profiles if row["model_id"] == model["id"])
        configurations.append({"model_id": model["id"], "model": model["label"], "developer": model["developer"],
            "api_id": model["model"], "service": model["service"], "provider_tag": model.get("provider_tag", ""),
            "main_attempts": cov.get("attempts", 0), "eligible_traits": eligible,
            "status": "main_tested" if model["id"] in tested else "setup_only_unavailable",
            "reason": "" if eligible else ("No trait has three complete assessments" if model["id"] in tested else "No generation access in final setup check"),
            **{name: cov.get(name, 0) for name in ("E", "A", "C", "ES", "I")}})
    write_csv(OUT / "model_configurations.csv", configurations)
    write_csv(OUT / "excluded_models.csv", [row for row in configurations if row["eligible_traits"] == 0])
    write_csv(OUT / "unreported_traits.csv", [{"model_id": row["model_id"], "model": row["model"], "trait": row["trait"],
              "complete_assessments": row["n"], "required_assessments": manifest["minimum_domain_n"],
              "reason": "Insufficient complete numeric assessments"} for row in profiles if row["eligible"] != "True"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive-only", action="store_true")
    parser.add_argument("--verify", action="store_true", help="Check publication aliases without writing or making API calls")
    args = parser.parse_args()
    current = ROOT / "results/current_manifest.json"
    if current.exists() and load(current).get("cohort") == "overall":
        raise SystemExit("The current publication covers the full study. Use publish_overall.py; modern exports remain in results/modern/ and archive/v6_pre_overall/.")
    if args.verify:
        publication = load(ROOT / "results/current_manifest.json")
        assert publication["cohort"] == "modern" and publication["aliases"] == ALIASES
        for alias, source in ALIASES.items():
            value = (ROOT / "results" / alias).read_bytes()
            assert value == (OUT / source).read_bytes(), "Stale alias: " + alias
            assert hashlib.sha256(value).hexdigest() == publication["sha256"][alias]
        archive_legacy()
        print(f"Verified {len(ALIASES)} modern publication aliases and preserved historical exports")
        return
    archive_legacy()
    if args.archive_only:
        print("Historical publication exports preserved in archive/v2/publication_exports")
        return
    publication_tables()
    hashes = {}
    for alias, source in ALIASES.items():
        target = ROOT / "results" / alias
        shutil.copy2(OUT / source, target)
        hashes[alias] = hashlib.sha256(target.read_bytes()).hexdigest()
    write_json(ROOT / "results/current_manifest.json", {"published_at": now(), "cohort": "modern",
               "source_directory": "results/modern", "aliases": ALIASES, "sha256": hashes})
    print("Published modern-model results; historical cohorts remain archived")


if __name__ == "__main__":
    main()
