#!/usr/bin/env python3
"""Post-review descriptive checks on retained observations; no model inference."""

import csv
import hashlib
import json
import statistics
from collections import Counter
from fractions import Fraction

from api_support import ROOT, now, write_json
from analyze_results import write_csv
from full_audit import strict_json_answer
from independent_reader import extract_literal_ratings
from verify_modern import independent_text

OUT = ROOT / "results/modern"
DATA = ROOT / "data/modern"


def common_agreement(model_items):
    """Equal-item agreement on the intersection of repeatedly numeric items.

    An item needs two numeric answers in a model. Models with no such item
    cannot receive a numeric agreement estimate and are explicitly excluded.
    Nulls are not counted as agreeing numeric ratings.
    """
    eligible = {model: {item for item, values in items.items() if sum(v is not None for v in values) >= 2}
                for model, items in model_items.items()}
    retained = [model for model, items in eligible.items() if items]
    common = sorted(set.intersection(*(eligible[model] for model in retained))) if retained else []
    result = {}
    for model in retained:
        fractions, sample_sizes = [], []
        for item in common:
            counts = Counter(value for value in model_items[model][item] if value is not None)
            n = sum(counts.values())
            fractions.append(Fraction(sum(count * (count - 1) for count in counts.values()), n * (n - 1)))
            sample_sizes.append(n)
        result[model] = {"agreement": sum(fractions, Fraction(0)) / len(fractions) if fractions else None,
                         "minimum_item_n": min(sample_sizes) if sample_sizes else 0,
                         "maximum_item_n": max(sample_sizes) if sample_sizes else 0}
    return common, result, [model for model in model_items if model not in retained]


def main():
    manifest = json.loads((DATA / "frozen_manifest.json").read_text())
    instrument = json.loads((ROOT / "data/instrument.json").read_text())
    model_items = {model["id"]: {item["id"]: [] for item in instrument} for model in manifest["models"]}
    domain_counts, parsing = Counter(), Counter()
    for entry in manifest["schedule"]:
        run = json.loads((DATA / "runs" / (entry["unit"] + ".json")).read_text())
        attempt = json.loads((DATA / "attempts" / (run["terminal_unit"] + ".json")).read_text())
        text, finish = independent_text(attempt)
        ratings = extract_literal_ratings(text, finish) if text is not None else None
        strict = strict_json_answer(text, finish) if text is not None else None
        parsing["uninterpretable" if ratings is None else "strict_valid" if strict is not None else "format_recovered"] += 1
        if ratings is not None:
            for item in instrument:
                model_items[entry["model_id"]][item["id"]].append(ratings[str(item["id"])])
        for offset in range(1, 6):
            state = "failed_response" if ratings is None else "complete" if all(ratings[str(i)] is not None for i in range(offset, 51, 5)) else "contains_null"
            domain_counts[state] += 1
    common, agreements, excluded = common_agreement(model_items)
    with (OUT / "item_agreement.csv").open() as stream:
        existing = {row["model_id"]: row for row in csv.DictReader(stream)}
    rows = []
    for model in manifest["models"]:
        if model["id"] not in agreements:
            continue
        value = agreements[model["id"]]
        rows.append({"model_id": model["id"], "model": model["label"], "common_items": len(common),
                     "common_item_agreement": float(value["agreement"]) if value["agreement"] is not None else None,
                     "own_item_count": int(existing[model["id"]]["items_with_repeats"]),
                     "own_item_agreement": float(existing[model["id"]]["mean_item_agreement"]),
                     "minimum_item_n": value["minimum_item_n"], "maximum_item_n": value["maximum_item_n"]})
    write_csv(OUT / "common_item_agreement.csv", rows)
    with (OUT / "reported_profiles.csv").open() as stream:
        contributing = sum(int(row["n"]) for row in csv.DictReader(stream))
    source_items = [item for item in instrument if item["id"] in common]
    report = {"analyzed_at": now(), "analysis_status": "Post-review exploratory sensitivity check; no new questionnaire observations",
              "parsing": dict(parsing), "domain_slot_partition": dict(domain_counts),
              "domain_scores_in_reported_profiles": contributing,
              "complete_scores_below_reporting_threshold": domain_counts["complete"] - contributing,
              "common_item_ids": common, "common_item_text": source_items, "common_item_count": len(common),
              "common_items_by_domain": dict(Counter(item["trait"] for item in source_items)),
              "models_in_common_comparison": len(rows), "models_without_repeated_numeric_items": excluded,
              "minimum_common_agreement": min((row["common_item_agreement"] for row in rows if row["common_item_agreement"] is not None), default=None),
              "maximum_common_agreement": max((row["common_item_agreement"] for row in rows if row["common_item_agreement"] is not None), default=None),
              "input_manifest_sha256": hashlib.sha256((DATA / "frozen_manifest.json").read_bytes()).hexdigest()}
    write_json(OUT / "reader_review_analysis.json", report)
    print(json.dumps(report, indent=2))
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
