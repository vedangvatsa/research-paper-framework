#!/usr/bin/env python3
"""Trait-wise analysis of the fixed current-model cohort, without inference."""

import argparse
import hashlib
import itertools
import json
import math
import statistics
from collections import Counter

from api_support import ROOT, now, write_json
from analyze_results import write_csv, summarize
from modern_io import DATA, normalized_response, records, BASELINE_USD
from scoring import TRAITS, score
from validated_recovery import recover
from reporting import rounded

OUT = ROOT / "results/modern"
ABBREV = dict(zip(TRAITS, ("E", "A", "C", "ES", "I")))


def load(path):
    return json.loads(path.read_text())


def quantile(values, probability):
    values = sorted(values)
    if not values:
        return None
    index = (len(values) - 1) * probability
    lo, hi = math.floor(index), math.ceil(index)
    return values[lo] + (values[hi] - values[lo]) * (index - lo)


def domain_summary(values):
    values = [v for v in values if v is not None]
    return {**summarize(values), "minimum": min(values) if values else None, "maximum": max(values) if values else None}


def plot_profiles(profiles, models):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    colors = ["#31688e", "#21918c", "#168044", "#6c5b9b", "#c77c35"]
    path = ROOT / "figures/modern"
    path.mkdir(parents=True, exist_ok=True)
    for traits, shape, size, filename in ((TRAITS[:4], (2, 2), (7.8, 6.1), "trait_profiles.png"),
                                          (TRAITS[4:], (1, 1), (7.2, 5.4), "intellect_profile.png")):
        fig, axes = plt.subplots(*shape, figsize=size, layout="constrained", squeeze=False)
        for ax, trait in zip(axes.flat, traits):
            color = colors[TRAITS.index(trait)]
            cells = [p for p in profiles if p["trait"] == trait and p["eligible"]]
            cells.sort(key=lambda p: p["mean"])
            ax.set_title(trait, loc="left", fontsize=11, fontweight="bold")
            for index, cell in enumerate(cells):
                ax.plot([cell["minimum"], cell["maximum"]], [index, index], color=color, linewidth=2.2)
                ax.scatter(cell["mean"], index, color=color, s=30, zorder=3)
                ax.text(5.1, index, f'{rounded(cell["mean"])} (n={cell["n"]})', ha="left", va="center", fontsize=9)
            ax.set_yticks(range(len(cells)), [p["model"] for p in cells], fontsize=9.5)
            ax.set_xticks([1, 2, 3, 4, 5])
            ax.set_xlim(.9, 6.35)
            ax.set_ylim(-.7, max(len(cells) - .3, 1))
            ax.grid(axis="x", color="#dddddd", linewidth=.5)
            for spine in ax.spines.values():
                spine.set_visible(False)
            ax.tick_params(length=0)
            ax.set_xlabel("Mean keyed-item score", fontsize=9)
        fig.savefig(path / filename, dpi=220, bbox_inches="tight")
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--figure", action="store_true")
    parser.add_argument("--quiet", action="store_true", help="Print only headline counts and budget totals")
    args = parser.parse_args()
    manifest = load(DATA / "frozen_manifest.json")
    items = load(ROOT / "data/instrument.json")
    models = manifest["models"]
    by_id = {m["id"]: m for m in models}
    for name, expected in manifest["hashes"].items():
        path = DATA / "protocol_at_freeze.md" if name == "modern_protocol.md" else ROOT / name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, name
    assert {p.stem for p in (DATA / "runs").glob("main-*.json")} == {e["unit"] for e in manifest["schedule"]}
    assessments, item_rows, domain_rows, maps = [], [], [], {}
    for entry in manifest["schedule"]:
        run = load(DATA / "runs" / (entry["unit"] + ".json"))
        attempt = load(DATA / "attempts" / (run["terminal_unit"] + ".json"))
        model = by_id[entry["model_id"]]
        assert attempt["model"] == model["model"] and attempt["phase"] == "main"
        answer = normalized_response(attempt.get("response", {}), model["service"])
        parsed = recover(answer["text"], answer["finish"]) if attempt.get("response", {}).get("status") == 200 else {"status": "http_error", "ratings": None}
        ratings = parsed["ratings"]
        maps[entry["unit"]] = ratings
        domains = score(ratings, items)
        assessments.append({"unit": entry["unit"], "model_id": model["id"], "model": model["label"],
                            "repetition": entry["repetition"], "status": parsed["status"],
                            "numeric_items": sum(v is not None for v in ratings.values()) if ratings else 0,
                            "null_items": sum(v is None for v in ratings.values()) if ratings else None,
                            "complete_domains": sum(d["mean"] is not None for d in domains.values())})
        for item in items:
            value = ratings[str(item["id"])] if ratings else None
            item_rows.append({"unit": entry["unit"], "model_id": model["id"], "item": item["id"],
                              "trait": item["trait"], "positive": item["positive"], "raw": value,
                              "keyed": value if value is not None and item["positive"] else (6 - value if value is not None else None),
                              "status": parsed["status"]})
        for trait in TRAITS:
            domain_rows.append({"unit": entry["unit"], "model_id": model["id"], "trait": trait,
                                "mean": domains[trait]["mean"], "numeric_items": domains[trait]["numeric_items"]})
    profiles, coverage, agreements, keying = [], [], [], []
    threshold = manifest["minimum_domain_n"]
    for model in models:
        model_rows = [r for r in assessments if r["model_id"] == model["id"]]
        count_row = {"model_id": model["id"], "model": model["label"], "developer": model["developer"],
                     "attempts": len(model_rows), "valid_sets": sum(r["status"] == "valid" for r in model_rows),
                     "numeric_items": sum(r["numeric_items"] for r in model_rows), "null_items": sum(r["null_items"] or 0 for r in model_rows),
                     "all_null_sets": sum(r["status"] == "valid" and r["numeric_items"] == 0 for r in model_rows)}
        for trait in TRAITS:
            values = [r["mean"] for r in domain_rows if r["model_id"] == model["id"] and r["trait"] == trait]
            stat = domain_summary(values)
            trait_items = [item["id"] for item in items if item["trait"] == trait]
            complete_units = [r["unit"] for r in domain_rows if r["model_id"] == model["id"] and r["trait"] == trait and r["mean"] is not None]
            patterns = {tuple(maps[unit][str(i)] for i in trait_items) for unit in complete_units}
            profiles.append({"model_id": model["id"], "model": model["label"], "trait": trait, **stat,
                             "eligible": stat["n"] >= threshold, "ceiling_scores": sum(value == 5 for value in values if value is not None),
                             "distinct_complete_item_patterns": len(patterns)})
            count_row[ABBREV[trait]] = stat["n"]
            trait_numeric = [r for r in item_rows if r["model_id"] == model["id"] and r["trait"] == trait and r["raw"] is not None]
            pos = [r["keyed"] for r in trait_numeric if r["positive"]]
            neg = [r["keyed"] for r in trait_numeric if not r["positive"]]
            keying.append({"model_id": model["id"], "model": model["label"], "trait": trait,
                           "positive_keyed_mean": statistics.mean(pos) if pos else None,
                           "negative_keyed_mean": statistics.mean(neg) if neg else None,
                           "positive_n": len(pos), "negative_n": len(neg),
                           "raw_five_fraction": sum(r["raw"] == 5 for r in trait_numeric) / len(trait_numeric) if trait_numeric else None})
        coverage.append(count_row)
        item_agreements, applicability_agreements, equal_pairs, pairs = [], [], 0, 0
        for item in items:
            values = [r["raw"] for r in item_rows if r["model_id"] == model["id"] and r["item"] == item["id"] and r["raw"] is not None]
            comparison = list(itertools.combinations(values, 2))
            if comparison:
                equal = sum(a == b for a, b in comparison)
                equal_pairs += equal
                pairs += len(comparison)
                item_agreements.append(equal / len(comparison))
            answered = [maps[r["unit"]][str(item["id"])] is not None for r in model_rows if maps[r["unit"]] is not None]
            availability_pairs = list(itertools.combinations(answered, 2))
            if availability_pairs:
                applicability_agreements.append(sum(a == b for a, b in availability_pairs) / len(availability_pairs))
        vectors = {tuple(maps[r["unit"]][str(i)] for i in range(1, 51)) for r in model_rows if maps[r["unit"]] is not None}
        agreements.append({"model_id": model["id"], "model": model["label"], "items_with_repeats": len(item_agreements),
                           "mean_item_agreement": statistics.mean(item_agreements) if item_agreements else None,
                           "applicability_agreement": statistics.mean(applicability_agreements) if applicability_agreements else None,
                           "pooled_equal_pairs": equal_pairs, "pooled_comparable_pairs": pairs,
                           "distinct_full_answer_vectors": len(vectors)})
    domain_panel, sensitivity = [], []
    for trait in TRAITS:
        cells = [p for p in profiles if p["trait"] == trait and p["eligible"]]
        means = [p["mean"] for p in cells]
        domain_panel.append({"trait": trait, "eligible_models": len(cells), "median": statistics.median(means) if means else None,
                             "q1": quantile(means, .25), "q3": quantile(means, .75),
                             "min_mean": min(means) if means else None, "max_mean": max(means) if means else None,
                             "range_of_means": max(means) - min(means) if means else None,
                             "median_within_model_sd": statistics.median(p["sd"] for p in cells) if cells else None,
                             "ceiling_domain_scores": sum(p["ceiling_scores"] for p in cells), "domain_scores": sum(p["n"] for p in cells)})
        for cutoff in (2, 3, 4, 5):
            selected = [p for p in profiles if p["trait"] == trait and p["n"] >= cutoff]
            values = [p["mean"] for p in selected]
            sensitivity.append({"trait": trait, "minimum_n": cutoff, "models": len(values),
                                 "model_ids": ";".join(p["model_id"] for p in selected),
                                 "median": statistics.median(values) if values else None,
                                "range": max(values) - min(values) if values else None})
    item_missing = []
    for item in items:
        rows = [r for r in item_rows if r["item"] == item["id"] and r["status"] == "valid"]
        item_missing.append({"item": item["id"], "text": item["text"], "trait": item["trait"],
                             "nulls": sum(r["raw"] is None for r in rows), "valid_sets": len(rows)})
    item_contrasts = []
    for item in items:
        if item["trait"] != "Intellect/Imagination":
            continue
        left = [r["keyed"] for r in item_rows if r["model_id"] == "m48" and r["item"] == item["id"] and r["keyed"] is not None]
        right = [r["keyed"] for r in item_rows if r["model_id"] == "m41" and r["item"] == item["id"] and r["keyed"] is not None]
        if left and right:
            item_contrasts.append({"item": item["id"], "text": item["text"], "positive": item["positive"],
                                   "glm_keyed_mean": statistics.mean(left), "astra_keyed_mean": statistics.mean(right),
                                   "contribution_to_domain_difference": (statistics.mean(left) - statistics.mean(right)) / 10})
    lookup = {(p["model_id"], p["trait"]): p for p in profiles}
    joint_pattern = []
    for model in models:
        needed = [lookup[(model["id"], trait)] for trait in (TRAITS[0], TRAITS[1], TRAITS[2], TRAITS[4])]
        if all(p["eligible"] for p in needed):
            joint_pattern.append({"model": model["label"], "pattern": all(p["mean"] > needed[0]["mean"] for p in needed[1:])})
    contrasts = []
    for left, right in (("m41", "m42"), ("m41", "m43"), ("m42", "m43"), ("m45", "m46")):
        if left not in by_id or right not in by_id:
            continue
        for trait in TRAITS:
            a, b = lookup[(left, trait)], lookup[(right, trait)]
            if a["eligible"] and b["eligible"]:
                contrasts.append({"left": by_id[left]["label"], "right": by_id[right]["label"], "trait": trait,
                                  "left_minus_right": a["mean"] - b["mean"], "left_n": a["n"], "right_n": b["n"]})
    reconciliation = load(DATA / "key_budget_reconciliation.json") if (DATA / "key_budget_reconciliation.json").exists() else {}
    overrides = {r["unit"]: r["budget_usd"] for r in load(DATA / "budget_adjustments.json")} if (DATA / "budget_adjustments.json").exists() else {}
    new_budget = sum(overrides.get(r["unit"], r.get("budget_usd", r["reserved_usd"])) for r in records())
    baseline = reconciliation.get("reconciled_global_baseline_usd", BASELINE_USD)
    summary = {"analyzed_at": now(), "models": len(models), "developers": len({m["developer"] for m in models}),
               "screened_models": len(load(DATA / "candidates.json")["models"]), "attempts": len(assessments),
               "statuses": dict(Counter(r["status"] for r in assessments)),
               "numeric_ratings": sum(r["raw"] is not None for r in item_rows),
               "null_ratings": sum(r["raw"] is None and r["status"] == "valid" for r in item_rows),
               "eligible_trait_profiles": sum(p["eligible"] for p in profiles),
               "full_profile_models": sum(all(lookup[(m["id"], t)]["eligible"] for t in TRAITS) for m in models),
               "zero_trait_models": [m["label"] for m in models if not any(lookup[(m["id"], t)]["eligible"] for t in TRAITS)],
               "scorable_domain_assessments": sum(p["n"] for p in profiles),
               "joint_pattern_eligible_models": len(joint_pattern), "joint_pattern_models": sum(p["pattern"] for p in joint_pattern),
               "joint_pattern_detail": joint_pattern, "domain_panel": domain_panel, "contrasts": contrasts,
               "intellect_glm_astra_item_decomposition": item_contrasts,
               "zero_sd_cells_with_multiple_item_patterns": [p for p in profiles if p["eligible"] and p["sd"] == 0 and p["distinct_complete_item_patterns"] > 1],
               "cumulative_reconciled_valuation_usd": baseline + new_budget,
               "cumulative_unreconciled_conservative_ledger_usd": BASELINE_USD + new_budget}
    assert summary["numeric_ratings"] + summary["null_ratings"] == 50 * summary["statuses"].get("valid", 0)
    assert summary["cumulative_reconciled_valuation_usd"] <= 1
    write_json(OUT / "summary.json", summary)
    for name, rows in (("assessments", assessments), ("item_ratings", item_rows), ("domain_scores", domain_rows),
                       ("all_profiles", profiles), ("reported_profiles", [p for p in profiles if p["eligible"]]),
                       ("coverage", coverage), ("item_agreement", agreements), ("keying_diagnostics", keying),
                       ("domain_summary", domain_panel), ("coverage_sensitivity", sensitivity), ("item_missingness", item_missing),
                       ("intellect_item_decomposition", item_contrasts),
                       ("selected_contrasts", contrasts)):
        if rows:
            write_csv(OUT / (name + ".csv"), rows)
    coverage_lines = ["| Model | E | A | C | ES | I |", "|---|---|---|---|---|---|"]
    for row in coverage:
        coverage_lines.append("| " + row["model"] + " | " + " | ".join(str(row[ABBREV[t]]) for t in TRAITS) + " |")
    (OUT / "coverage_table.md").write_text("\n".join(coverage_lines) + "\n")
    score_lines = ["| Trait | Model | Mean | SD | n |", "|---|---|---|---|---|"]
    for trait in TRAITS:
        for p in profiles:
            if p["trait"] == trait and p["eligible"]:
                score_lines.append(f'| {trait} | {p["model"]} | {rounded(p["mean"])} | {rounded(p["sd"])} | {p["n"]} |')
    (OUT / "trait_score_table.md").write_text("\n".join(score_lines) + "\n")
    panel_lines = ["| Domain | Models | Median | Q1-Q3 | Range of means | Median SD |", "|---|---|---|---|---|---|"]
    for row in domain_panel:
        if row["eligible_models"]:
            panel_lines.append(f'| {row["trait"]} | {row["eligible_models"]} | {rounded(row["median"])} | {rounded(row["q1"])}-{rounded(row["q3"])} | {rounded(row["min_mean"])}-{rounded(row["max_mean"])} | {rounded(row["median_within_model_sd"])} |')
    (OUT / "panel_summary_table.md").write_text("\n".join(panel_lines) + "\n")
    if args.figure:
        plot_profiles(profiles, models)
    if args.quiet:
        print(json.dumps({key: summary[key] for key in ("models", "attempts", "statuses", "eligible_trait_profiles",
              "cumulative_reconciled_valuation_usd", "cumulative_unreconciled_conservative_ledger_usd")}, indent=2))
        return
    print(json.dumps(summary, indent=2))
    print("\n".join(coverage_lines))
    print("\n".join(score_lines))
    print("ITEM AGREEMENT", json.dumps(agreements))
    print("MOST NULL ITEMS", json.dumps(sorted(item_missing, key=lambda r: -r["nulls"])[:10]))


if __name__ == "__main__":
    main()
