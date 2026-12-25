#!/usr/bin/env python3
"""Exploratory finite-data stability, ordinal ordering, and completion bounds."""

import bisect
import hashlib
import itertools
import json
import math
import shutil
import statistics
from collections import defaultdict
from fractions import Fraction

from api_support import ROOT, now, write_json
from analyze_results import write_csv
from full_audit import TRAITS
from overall_details import OUT, rows
from reporting import rounded

DEEP = OUT / "deep"


def dominates(left, right):
    """Strict first-order dominance of keyed categories, not latent traits."""
    margins = [Fraction(sum(v <= k for v in right), len(right)) - Fraction(sum(v <= k for v in left), len(left)) for k in range(1, 5)]
    return all(v >= 0 for v in margins) and any(v > 0 for v in margins), margins


def completion_bounds(known, total_positions):
    assert total_positions >= len(known) and total_positions > 0
    missing = total_positions - len(known)
    return Fraction(sum(known) + missing, total_positions), Fraction(sum(known) + 5 * missing, total_positions)


def subset_order_counts(left, right):
    """Compare every Cartesian pair; duplicate sums retain multiplicity."""
    right = sorted(right)
    higher = sum(bisect.bisect_left(right, value) for value in left)
    tied = sum(bisect.bisect_right(right, value) - bisect.bisect_left(right, value) for value in left)
    return higher, tied, len(left) * len(right) - higher - tied


def archive_previous():
    folder = ROOT / "archive/v7_pre_deeper_analysis"
    marker = folder / "manifest.json"
    if marker.exists():
        for name, digest in json.loads(marker.read_text())["sha256"].items():
            assert hashlib.sha256((folder / name).read_bytes()).hexdigest() == digest
        return
    names = ["ipip50_comparison.md", "template.pdf", "template.tex", "supplement.md", "supplement.html", "manuscript.html",
             "README.md", "FACT_CHECK.md", "DRAFT_REVIEW.md", "CORRECTNESS_AUDIT.md", "DATA_DICTIONARY.md", "SENTENCE_AUDIT.md",
             "build_tex.py", "generate_overall_supplement.py", "audit_overall_paper.py", "verify_overall.py", "results/current_manifest.json"]
    names += [str(path.relative_to(ROOT)) for path in OUT.glob("*") if path.is_file()]
    hashes = {}
    for name in names:
        target = folder / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, target)
        hashes[name] = hashlib.sha256(target.read_bytes()).hexdigest()
    write_json(marker, {"archived_at": now(), "scope": "ALL-1 scientific text/results, after requested header removal and before deeper exploratory reanalysis; original delivered ALL-1 ZIP also preserved", "sha256": hashes})


def main():
    archive_previous()
    instrument = json.loads((ROOT / "data/instrument.json").read_text())
    models = {r["model_id"]: r for r in json.loads((OUT / "model_settings.json").read_text())}
    profiles = {(r["model_id"], r["trait"]): r for r in rows("all_profiles.csv")}
    full = {mid for mid in models if all(profiles[(mid, t)]["eligible"] == "True" for t in TRAITS)}
    by_unit, known, nulls, failed = defaultdict(dict), defaultdict(list), defaultdict(int), defaultdict(int)
    unit_model = {}
    for r in rows("item_ratings.csv"):
        key = r["model_id"], r["trait"]
        if r["raw"]:
            known[key].append(int(r["keyed"]))
        elif r["status"] == "valid":
            nulls[key] += 1
        else:
            failed[key] += 1
        if r["status"] == "valid":
            by_unit[r["unit"]][int(r["item"])] = int(r["keyed"]) if r["raw"] else None
            unit_model[r["unit"]] = r["model_id"]
    bounds, bound_lookup = [], {}
    for mid, model in models.items():
        for trait in TRAITS:
            values = known[(mid, trait)]
            positions = 10 * model["planned"]
            lo, hi = completion_bounds(values, positions)
            assert positions == len(values) + nulls[(mid, trait)] + failed[(mid, trait)]
            row = {"model_id": mid, "model": model["model"], "trait": trait, "positions": positions,
                   "known_numeric": len(values), "explicit_null": nulls[(mid, trait)], "unobserved_failed": failed[(mid, trait)],
                   "lower": float(lo), "upper": float(hi), "width": float(hi - lo), "known_sum": sum(values)}
            bounds.append(row)
            bound_lookup[(mid, trait)] = (lo, hi)
    directions = []
    for mid, model in models.items():
        margins = {trait: bound_lookup[(mid, trait)][0] - bound_lookup[(mid, TRAITS[0])][1] for trait in (TRAITS[1], TRAITS[2], TRAITS[4])}
        directions.append({"model_id": mid, "model": model["model"], "complete_profile": mid in full,
                           **{trait + "_minus_E_lower": float(v) for trait, v in margins.items()}, "all_three_guaranteed": all(v > 0 for v in margins.values())})
    ordinal, orientation = [], []
    exact_orientation = defaultdict(list)
    for mid in sorted(full):
        maps = [v for unit, v in by_unit.items() if unit_model[unit] == mid and all(value is not None for value in v.values())]
        samples = {t: [m[i["id"]] for m in maps for i in instrument if i["trait"] == t] for t in TRAITS}
        for trait in (TRAITS[1], TRAITS[2], TRAITS[4]):
            present, margins = dominates(samples[trait], samples[TRAITS[0]])
            ordinal.append({"model_id": mid, "model": models[mid]["model"], "trait": trait, "joint_complete_n": len(maps),
                            "trait_mean": float(Fraction(sum(samples[trait]), len(samples[trait]))),
                            "E_mean": float(Fraction(sum(samples[TRAITS[0]]), len(samples[TRAITS[0]]))),
                            "first_order_dominates_E": present, **{f"cdf_margin_at_{i+1}": float(v) for i, v in enumerate(margins)}})
        for trait in TRAITS:
            pos = [m[i["id"]] for m in maps for i in instrument if i["trait"] == trait and i["positive"]]
            neg = [m[i["id"]] for m in maps for i in instrument if i["trait"] == trait and not i["positive"]]
            pos_mean, neg_mean = Fraction(sum(pos), len(pos)), Fraction(sum(neg), len(neg))
            exact_orientation[trait].append((pos_mean, neg_mean, neg_mean - pos_mean))
            orientation.append({"model_id": mid, "model": models[mid]["model"], "trait": trait, "joint_complete_n": len(maps),
                                "positive_keyed_mean": float(pos_mean), "negative_keyed_mean": float(neg_mean), "negative_minus_positive": float(neg_mean - pos_mean)})
    polarity = []
    for trait in TRAITS:
        group = [r for r in orientation if r["trait"] == trait]
        polarity.append({"trait": trait, "models": len(group), "median_positive": float(statistics.median(r[0] for r in exact_orientation[trait])),
                         "median_negative": float(statistics.median(r[1] for r in exact_orientation[trait])),
                         "median_paired_difference": float(statistics.median(r[2] for r in exact_orientation[trait])),
                         "negative_higher_models": sum(r["negative_minus_positive"] > 0 for r in group)})
    score_vectors = defaultdict(list)
    for r in rows("domain_scores.csv"):
        if r["mean"]:
            value = Fraction(r["mean"]) * 10
            assert value.denominator == 1
            score_vectors[(r["model_id"], r["trait"])].append(int(value))
    subsets, subset_rows = {}, []
    for key, profile in profiles.items():
        if profile["eligible"] != "True":
            continue
        sums = sorted(sum(combination) for combination in itertools.combinations(score_vectors[key], 3))
        subsets[key] = sums
        subset_rows.append({"model_id": key[0], "model": models[key[0]]["model"], "trait": key[1], "setting": models[key[0]]["setting"],
                            "complete_scores": len(score_vectors[key]), "subsets": len(sums),
                            "minimum_3_score_mean": min(sums) / 30, "maximum_3_score_mean": max(sums) / 30,
                            "span": (max(sums) - min(sums)) / 30})
    pairs, stability = [], []
    for setting in ("10-repeat", "5-repeat", "3-repeat"):
        for trait in TRAITS:
            selected = [mid for mid, model in models.items() if model["setting"] == setting and (mid, trait) in subsets]
            group = []
            for a, b in itertools.combinations(selected, 2):
                left, right = subsets[(a, trait)], subsets[(b, trait)]
                greater, tied, lower = subset_order_counts(left, right)
                difference = Fraction(sum(score_vectors[(a, trait)]), 10 * len(score_vectors[(a, trait)])) - Fraction(sum(score_vectors[(b, trait)]), 10 * len(score_vectors[(b, trait)]))
                retained = greater if difference > 0 else lower if difference < 0 else None
                row = {"setting": setting, "trait": trait, "left_id": a, "right_id": b, "left": models[a]["model"], "right": models[b]["model"],
                       "point_difference": float(difference), "left_subsets": len(left), "right_subsets": len(right), "cartesian_pairs": len(left) * len(right),
                       "left_higher": greater, "tied": tied, "right_higher": lower,
                       "full_order_retained": retained / (len(left) * len(right)) if retained is not None else None,
                       "stability_evaluable": len(left) > 1 and len(right) > 1 and difference != 0}
                pairs.append(row)
                if row["stability_evaluable"]:
                    group.append(row)
            stability.append({"setting": setting, "trait": trait, "eligible_models": len(selected), "all_model_pairs": math.comb(len(selected), 2),
                              "evaluable_non_tied_pairs": len(group),
                              **{f"stable_at_{cut}": sum(Fraction(round(r["full_order_retained"] * r["cartesian_pairs"]), r["cartesian_pairs"]) >= Fraction(cut, 100) for r in group) for cut in (80, 90, 95, 100)}})
    DEEP.mkdir(exist_ok=True)
    for name, values in (("completion_bounds", bounds), ("bounded_directions", directions), ("ordinal_profiles", ordinal),
                         ("polarity_models", orientation), ("polarity_summary", polarity), ("three_score_subsets", subset_rows),
                         ("pair_stability", pairs), ("stability_summary", stability)):
        write_csv(DEEP / (name + ".csv"), values)
    ordinal_all = [mid for mid in sorted(full) if all(r["first_order_dominates_E"] for r in ordinal if r["model_id"] == mid)]
    summary = {"analyzed_at": now(), "ordinal_complete_profiles": len(full), "ordinal_all_three_dominance_models": len(ordinal_all),
               "ordinal_all_three_ids": ordinal_all, "ordinal_dominance_by_trait": {t: sum(r["first_order_dominates_E"] for r in ordinal if r["trait"] == t) for t in (TRAITS[1], TRAITS[2], TRAITS[4])},
               "ordinal_crossing_profiles": [models[mid]["model"] for mid in sorted(full) if mid not in ordinal_all],
               "bounded_all_three_guaranteed_models": sum(r["all_three_guaranteed"] for r in directions),
               "bounded_guaranteed_ids": [r["model_id"] for r in directions if r["all_three_guaranteed"]],
               "bounded_guaranteed_partial_profiles": [r["model"] for r in directions if r["all_three_guaranteed"] and not r["complete_profile"]],
               "bounded_by_trait": {t: sum(r[t + "_minus_E_lower"] > 0 for r in directions) for t in (TRAITS[1], TRAITS[2], TRAITS[4])},
               "bound_width_medians": {t: statistics.median(r["width"] for r in bounds if r["trait"] == t) for t in TRAITS},
               "polarity": polarity, "stability": stability,
               "limits": "Exploratory finite observed-subset frequencies, not inferential probabilities. Bounds are hypothetical numerical completions, not imputation. Ordinal results concern keyed response categories, not calibrated latent traits. Settings and models are confounded."}
    write_json(DEEP / "summary.json", summary)
    table = ["| Domain | Eligible models | Evaluable pairs | Stable at 80% | Stable at 95% | Stable at 100% |", "|---|---|---|---|---|---|"]
    for row in stability:
        if row["setting"] == "10-repeat":
            table.append(f'| {row["trait"]} | {row["eligible_models"]} | {row["evaluable_non_tied_pairs"]} | {row["stable_at_80"]} | {row["stable_at_95"]} | {row["stable_at_100"]} |')
    (DEEP / "stability_table.md").write_text("\n".join(table) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
