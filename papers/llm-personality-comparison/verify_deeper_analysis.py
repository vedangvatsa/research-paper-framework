#!/usr/bin/env python3
"""Recompute deeper analyses from raw literal answers, independently of exports."""

import csv
import hashlib
import itertools
import json
import math
import statistics
from collections import Counter, defaultdict
from fractions import Fraction

from api_support import ROOT, now, write_json
from full_audit import TRAITS, NEGATIVE, check, exact_scores, indexed, response_text
from closing_brace_reader import extract_literal_ratings
from verify_modern import independent_text
from verify_overall import BATCHES, close
from audit_modern_details import display

OUT = ROOT / "results/overall/deep"


def load(path):
    return json.loads(path.read_text())


def rows(name):
    with (OUT / (name + ".csv")).open() as stream:
        return list(csv.DictReader(stream))


def verify_extra_supplement():
    supplement = load(OUT.parent / "supplement_tables.json")
    summary = load(OUT / "verification.json")
    for name, digest in summary["data_sha256"].items():
        check(hashlib.sha256((OUT / name).read_bytes()).hexdigest() == digest, "Deep-analysis verification is stale")
    ordinal = rows("ordinal_profiles")
    expected = []
    for mid in sorted({r["model_id"] for r in ordinal}):
        group = [r for r in ordinal if r["model_id"] == mid]
        expected.append([group[0]["model"], group[0]["joint_complete_n"], *["Yes" if r["first_order_dominates_E"] == "True" else "Not established" for r in group]])
    check(supplement["S9"]["rows"] == expected, "Ordinal supplement differs")
    expected = [[r[k] for k in ("setting", "trait", "eligible_models", "all_model_pairs", "evaluable_non_tied_pairs", "stable_at_80", "stable_at_90", "stable_at_95", "stable_at_100")] for r in rows("stability_summary")]
    check(supplement["S10"]["rows"] == expected, "Stability supplement differs")
    from overall_details import rows as overall_rows
    bounds, directions = rows("completion_bounds"), {r["model_id"]: r for r in rows("bounded_directions")}
    expected = []
    for model in overall_rows("model_configurations.csv"):
        group = [r for r in bounds if r["model_id"] == model["model_id"]]
        expected.append([model["model"], *[display(r["lower"]) + "-" + display(r["upper"]) for r in group], "Guaranteed" if directions[model["model_id"]]["all_three_guaranteed"] == "True" else "Not guaranteed"])
    check(supplement["S11"]["rows"] == expected, "Bound supplement differs")
    expected = [[r["trait"], r["models"], display(r["median_positive"]), display(r["median_negative"]), display(r["median_paired_difference"]), r["negative_higher_models"]] for r in rows("polarity_summary")]
    check(supplement["S12"]["rows"] == expected, "Polarity supplement differs")
    expected = [[r["model"], r["recorded_main_slots"], "Yes" if r["all_50_items_in_every_main_request"] == "True" else "Setup only",
                 "Yes" if r["all_5_domains_processed_each_slot"] == "True" else "No main data", r["usable_responses"], r["eligible_domains"],
                 "Yes" if r["numeric_agreement_evaluable"] == "True" else "Insufficient support"] for r in overall_rows("test_participation.csv")]
    check(supplement["S13"]["rows"] == expected, "Participation supplement differs")


def main():
    instrument = load(ROOT / "data/instrument.json")
    models, by_model = {}, defaultdict(list)
    for batch, directory, planned in BATCHES:
        folder = ROOT / directory
        manifest = load(folder / "frozen_manifest.json")
        modern = batch not in ("original", "extension")
        for model in manifest["models"]:
            models[model["id"]] = {**model, "planned": planned}
        for entry in manifest["schedule"]:
            run = load(folder / "runs" / (entry["unit"] + ".json"))
            attempt = load(folder / "attempts" / (run["terminal_unit" if modern else "terminal_attempt_id"] + ".json"))
            text, finish = independent_text(attempt) if modern else response_text(attempt)[:2]
            values = extract_literal_ratings(text, finish) if text is not None else None
            by_model[entry["model_id"]].append(values)
    scores = {(mid, trait): [exact_scores(values)[trait] for values in observations if exact_scores(values)[trait] is not None]
              for mid, observations in by_model.items() for trait in TRAITS}
    eligible = {key for key, values in scores.items() if len(values) >= max(3, (models[key[0]]["planned"] + 1) // 2)}
    full = {mid for mid in models if all((mid, t) in eligible for t in TRAITS)}
    bounds = indexed(rows("completion_bounds"), ("model_id", "trait"))
    bound_values = {}
    for mid, observations in by_model.items():
        for trait in TRAITS:
            selected = [item["id"] for item in instrument if item["trait"] == trait]
            low = high = missing = explicit_null = failed = known_sum = 0
            for answer in observations:
                for i in selected:
                    value = answer[str(i)] if answer is not None else None
                    if value is None:
                        low += 1
                        high += 5
                        missing += 1
                        explicit_null += answer is not None
                        failed += answer is None
                    else:
                        contribution = 6 - value if i in NEGATIVE else value
                        low += contribution
                        high += contribution
                        known_sum += contribution
            denominator = 10 * models[mid]["planned"]
            target = bounds[(mid, trait)]
            check([int(target[f]) for f in ("positions", "known_numeric", "explicit_null", "unobserved_failed", "known_sum")] == [denominator, denominator - missing, explicit_null, failed, known_sum], "Bound accounting differs")
            lo, hi = Fraction(low, denominator), Fraction(high, denominator)
            close(target["lower"], lo, "Lower completion bound differs")
            close(target["upper"], hi, "Upper completion bound differs")
            close(target["width"], hi - lo, "Completion width differs")
            bound_values[(mid, trait)] = lo, hi
    check(set(bounds) == {(mid, t) for mid in models for t in TRAITS}, "Missing bound cells")
    directions = indexed(rows("bounded_directions"), ("model_id",))
    guaranteed = []
    for mid in models:
        margins = [bound_values[(mid, t)][0] - bound_values[(mid, TRAITS[0])][1] for t in (TRAITS[1], TRAITS[2], TRAITS[4])]
        expected = all(v > 0 for v in margins)
        check(directions[(mid,)]["all_three_guaranteed"] == str(expected), "Bounded direction differs")
        if expected:
            guaranteed.append(mid)
    ordinal = indexed(rows("ordinal_profiles"), ("model_id", "trait"))
    orientations = indexed(rows("polarity_models"), ("model_id", "trait"))
    ordinal_flags, polarity_values = {}, defaultdict(list)
    for mid in sorted(full):
        observations = [r for r in by_model[mid] if r is not None and all(v is not None for v in r.values())]
        vectors = {t: [6 - answer[str(i["id"])] if i["id"] in NEGATIVE else answer[str(i["id"])] for answer in observations for i in instrument if i["trait"] == t] for t in TRAITS}
        for trait in (TRAITS[1], TRAITS[2], TRAITS[4]):
            # Survival-function inequalities are equivalent to production CDFs.
            margins = [Fraction(sum(v >= k for v in vectors[trait]), len(vectors[trait])) - Fraction(sum(v >= k for v in vectors[TRAITS[0]]), len(vectors[TRAITS[0]])) for k in range(2, 6)]
            present = min(margins) >= 0 and max(margins) > 0
            ordinal_flags[(mid, trait)] = present
            target = ordinal[(mid, trait)]
            check(target["first_order_dominates_E"] == str(present) and int(target["joint_complete_n"]) == len(observations), "Ordinal direction/count differs")
            for index, value in enumerate(margins, 1):
                close(target[f"cdf_margin_at_{index}"], value, "CDF/survival margin differs")
        for trait in TRAITS:
            positive, negative = [], []
            for answer in observations:
                for item in instrument:
                    if item["trait"] == trait:
                        if item["id"] in NEGATIVE:
                            negative.append(6 - answer[str(item["id"])])
                        else:
                            positive.append(answer[str(item["id"])])
            pos, neg = Fraction(sum(positive), len(positive)), Fraction(sum(negative), len(negative))
            target = orientations[(mid, trait)]
            close(target["positive_keyed_mean"], pos, "Positive orientation mean differs")
            close(target["negative_keyed_mean"], neg, "Negative orientation mean differs")
            close(target["negative_minus_positive"], neg - pos, "Paired orientation difference differs")
            polarity_values[trait].append((pos, neg, neg - pos))
    for r in rows("polarity_summary"):
        vals = polarity_values[r["trait"]]
        for index, field in enumerate(("median_positive", "median_negative", "median_paired_difference")):
            close(r[field], statistics.median(v[index] for v in vals), "Polarity median differs")
        check(int(r["negative_higher_models"]) == sum(v[2] > 0 for v in vals), "Polarity direction count differs")
    subset_rows = indexed(rows("three_score_subsets"), ("model_id", "trait"))
    check(set(subset_rows) == eligible, "Subset roster differs")
    distributions = {}
    for key in eligible:
        # Exact rational averages and frequency multiplication, without bisect.
        freq = Counter(sum(values) / 3 for values in itertools.combinations(scores[key], 3))
        distributions[key] = freq
        target = subset_rows[key]
        check(int(target["subsets"]) == sum(freq.values()) == math.comb(len(scores[key]), 3), "Subset count differs")
        close(target["minimum_3_score_mean"], min(freq), "Subset minimum differs")
        close(target["maximum_3_score_mean"], max(freq), "Subset maximum differs")
    pairs = indexed(rows("pair_stability"), ("setting", "trait", "left_id", "right_id"))
    summaries = indexed(rows("stability_summary"), ("setting", "trait"))
    expected_pair_keys = set()
    for planned in (10, 5, 3):
        setting = f"{planned}-repeat"
        for trait in TRAITS:
            selected = [mid for mid, model in models.items() if model["planned"] == planned and (mid, trait) in eligible]
            evaluable, cut_counts = 0, Counter()
            for a, b in itertools.combinations(selected, 2):
                key = setting, trait, a, b
                expected_pair_keys.add(key)
                row = pairs[key]
                left, right = distributions[(a, trait)], distributions[(b, trait)]
                counts = Counter()
                for x, nx in left.items():
                    for y, ny in right.items():
                        counts[(x > y) - (x < y)] += nx * ny
                check([int(row[f]) for f in ("left_higher", "tied", "right_higher")] == [counts[1], counts[0], counts[-1]], "Pairwise subset enumeration differs")
                count = sum(counts.values())
                check(int(row["cartesian_pairs"]) == count, "Subset pair denominator differs")
                difference = statistics.mean(scores[(a, trait)]) - statistics.mean(scores[(b, trait)])
                close(row["point_difference"], difference, "Point difference differs")
                can_evaluate = sum(left.values()) > 1 and sum(right.values()) > 1 and difference != 0
                check(row["stability_evaluable"] == str(can_evaluate), "Degenerate subset counted as evidence")
                if difference:
                    retained = Fraction(counts[1 if difference > 0 else -1], count)
                    close(row["full_order_retained"], retained, "Ordering stability differs")
                else:
                    check(row["full_order_retained"] == "", "Invented ordering of tied point means")
                if can_evaluate:
                    evaluable += 1
                    for cut in (80, 90, 95, 100):
                        cut_counts[cut] += retained >= Fraction(cut, 100)
            summary_row = summaries[(setting, trait)]
            check(int(summary_row["evaluable_non_tied_pairs"]) == evaluable, "Stability denominator differs")
            check(all(int(summary_row[f"stable_at_{cut}"]) == cut_counts[cut] for cut in (80, 90, 95, 100)), "Threshold stability totals differ")
    check(set(pairs) == expected_pair_keys, "Pair roster differs")
    summary = load(OUT / "summary.json")
    dominating = [mid for mid in sorted(full) if all(ordinal_flags[(mid, t)] for t in (TRAITS[1], TRAITS[2], TRAITS[4]))]
    check(dominating == summary["ordinal_all_three_ids"] and len(dominating) == summary["ordinal_all_three_dominance_models"], "Ordinal summary differs")
    check(guaranteed == summary["bounded_guaranteed_ids"] and len(guaranteed) == summary["bounded_all_three_guaranteed_models"], "Bound summary differs")
    report = {"checked_at": now(), "raw_main_responses_reconstructed": sum(map(len, by_model.values())), "completion_bound_cells": len(bounds),
              "ordinal_contrasts": len(ordinal), "polarity_model_domains": len(orientations), "equal_repeat_profile_cells": len(distributions),
              "within_setting_pair_comparisons": len(pairs), "ordinal_all_three_models": len(dominating), "bounded_all_three_models": len(guaranteed),
              "all_checks_passed": True, "scope": "Independent finite-data arithmetic, not out-of-sample stability or behavioral validity"}
    report["data_sha256"] = {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in OUT.glob("*.csv")}
    write_json(OUT / "verification.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
