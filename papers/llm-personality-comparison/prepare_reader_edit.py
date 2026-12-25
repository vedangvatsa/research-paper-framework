#!/usr/bin/env python3
"""Preserve the preceding paper and create reader-facing comparison examples."""

import hashlib
import json
import shutil

from api_support import ROOT, now, write_json
from overall_details import OUT, rows
from reporting import rounded


def main():
    destination = ROOT / "archive/v8_pre_plain_language"
    marker = destination / "manifest.json"
    if not marker.exists():
        files = ["ipip50_comparison.md", "template.pdf", "template.tex", "template.log", "build_tex.py", "supplement.md", "supplement.html", "manuscript.html",
                 "README.md", "DRAFT_REVIEW.md", "CORRECTNESS_AUDIT.md", "FACT_CHECK.md", "DATA_DICTIONARY.md", "SENTENCE_AUDIT.md",
                 "audit_overall_paper.py", "verify_overall.py", "generate_overall_supplement.py", "release_version.py", "results/current_manifest.json"]
        files += [str(p.relative_to(ROOT)) for p in OUT.glob("*.json")]
        hashes = {}
        for name in files:
            target = destination / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, target)
            hashes[name] = hashlib.sha256(target.read_bytes()).hexdigest()
        write_json(marker, {"archived_at": now(), "scope": "ALL-2 manuscript and publication code before plain-language/layout edit; paid pilot records are separate", "sha256": hashes})
    for name, digest in json.loads(marker.read_text())["sha256"].items():
        assert hashlib.sha256((destination / name).read_bytes()).hexdigest() == digest
    lookup = {(r["left_id"], r["right_id"], r["trait"]): r for r in rows("deep/pair_stability.csv")}
    table = ["| Models compared (first / second) | Trait | Mean difference | Comparisons | Order reversed |", "|---|---|---|---|---|"]
    examples = []
    for key in (("m23", "m24", "Extraversion"), ("m23", "m24", "Conscientiousness"), ("m50", "m52", "Extraversion"), ("m46", "m52", "Extraversion")):
        row = lookup[key]
        reverse = int(row["right_higher"] if float(row["point_difference"]) > 0 else row["left_higher"])
        assert int(row["tied"]) == 0
        values = [row["left"] + " / " + row["right"], row["trait"], rounded(row["point_difference"]), f'{int(row["cartesian_pairs"]):,}', str(reverse)]
        table.append("| " + " | ".join(values) + " |")
        examples.append({"left_id": key[0], "right_id": key[1], "trait": key[2], "cells": values})
    (OUT / "deep/stability_examples.md").write_text("\n".join(table) + "\n")
    write_json(OUT / "deep/stability_examples.json", examples)
    print("Preserved ALL-2; generated four examples from independently verified pair comparisons")


if __name__ == "__main__":
    main()
