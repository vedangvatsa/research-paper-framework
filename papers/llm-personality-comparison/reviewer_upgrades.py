#!/usr/bin/env python3
"""Compute verified reviewer-requested diagnostics from existing raw records.

Zero API calls. Preserves all frozen raw files and prior CSV exports untouched.
Outputs land in results/overall/reviewer_upgrades/.
"""

from __future__ import annotations

import collections
import csv
import json
from pathlib import Path

from closing_brace_recovery import recover as recover_text

ROOT = Path(__file__).resolve().parent
OVERALL = ROOT / "results/overall"
OUT = OVERALL / "reviewer_upgrades"
TRAITS = [
    "Extraversion",
    "Agreeableness",
    "Conscientiousness",
    "Emotional Stability",
    "Intellect/Imagination",
]


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, rows: list[dict], fieldnames: list[str] | None = None) -> None:
    if not rows:
        path.write_text("")
        return
    cols = fieldnames or list(rows[0].keys())
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    admins = load_csv(OVERALL / "administrations.csv")
    item_ratings = load_csv(OVERALL / "item_ratings.csv")
    all_profiles = load_csv(OVERALL / "all_profiles.csv")
    coverage = load_csv(OVERALL / "coverage.csv")
    keying = load_csv(OVERALL / "keying_diagnostics.csv")
    bounded = load_csv(OVERALL / "deep/bounded_directions.csv")
    ordinal = load_csv(OVERALL / "deep/ordinal_profiles.csv")
    pair_stab = load_csv(OVERALL / "deep/pair_stability.csv")
    models = {r["model_id"]: r for r in load_csv(OVERALL / "model_configurations.csv")}

    # 1. Exact format-recovery breakdown across all 57 recovered maps
    rec_rows = []
    rec_norm_counts = collections.Counter()
    rec_by_model = collections.defaultdict(collections.Counter)
    for r in admins:
        if r["format_recovered"] != "True":
            continue
        attempt = json.loads((ROOT / r["source_attempt"]).read_text())
        data = (attempt.get("response") or {}).get("data") or {}
        choices = data.get("choices") or []
        txt = ((choices[0].get("message") or {}).get("content") or "") if choices else ""
        res = recover_text(txt, attempt.get("finish_reason"))
        norms = tuple(sorted(set(res.get("normalizations") or [])))
        label = "+".join(norms) if norms else "unknown"
        rec_norm_counts[label] += 1
        rec_by_model[r["model"]][label] += 1
        rec_rows.append(
            {
                "unit": r["unit"],
                "model_id": r["model_id"],
                "model": r["model"],
                "setting": r["setting"],
                "json_control": models[r["model_id"]]["json_control"],
                "normalizations": label,
            }
        )
    write_csv(OUT / "format_recovery_breakdown.csv", rec_rows)

    # 2. Chance-adjusted agreement & rating distributions for all 55 configurations
    by_model_valid = collections.defaultdict(list)
    by_model_unit = collections.defaultdict(lambda: collections.defaultdict(dict))
    for r in item_ratings:
        if r["status"] != "valid":
            continue
        by_model_valid[r["model_id"]].append(r)
        by_model_unit[r["model_id"]][r["unit"]][int(r["item"])] = r["raw"]

    agree_rows = []
    missing_cat_models = []
    for mid, m in sorted(models.items()):
        sub = by_model_valid[mid]
        num_vals = [r["raw"] for r in sub if r["raw"] != ""]
        c = collections.Counter(num_vals)
        tot = len(num_vals)
        p_e = sum((v / tot) ** 2 for v in c.values()) if tot > 0 else None

        by_it = collections.defaultdict(list)
        for r in sub:
            if r["raw"] != "":
                by_it[int(r["item"])].append(r["raw"])
        item_ag = []
        for it, vals in by_it.items():
            if len(vals) >= 2:
                n = len(vals)
                eq = sum(1 for i in range(n) for j in range(i + 1, n) if vals[i] == vals[j])
                item_ag.append(eq / (n * (n - 1) / 2))
        p_o = (sum(item_ag) / len(item_ag)) if item_ag else None
        approx_kappa = None
        if p_o is not None and p_e is not None and p_e < 1.0:
            approx_kappa = (p_o - p_e) / (1.0 - p_e)

        # Unique full vectors and constant items across usable runs
        runs = by_model_unit[mid]
        n_runs = len(runs)
        uniq_vecs = len({tuple(sorted(d.items())) for d in runs.values()}) if n_runs else 0
        by_it_all = collections.defaultdict(set)
        for d in runs.values():
            for k, v in d.items():
                by_it_all[k].add(v)
        const_items = sum(1 for s in by_it_all.values() if len(s) == 1) if n_runs >= 2 else None

        missing_cats = [str(k) for k in range(1, 6) if c.get(str(k), 0) == 0]
        if missing_cats and tot >= 30:
            missing_cat_models.append(
                {
                    "model_id": mid,
                    "model": m["model"],
                    "setting": m["setting"],
                    "numeric_positions": tot,
                    "missing_categories": ";".join(missing_cats),
                    "distribution": json.dumps({str(k): c.get(str(k), 0) for k in range(1, 6)}),
                }
            )

        agree_rows.append(
            {
                "model_id": mid,
                "model": m["model"],
                "setting": m["setting"],
                "valid_runs": n_runs,
                "repeated_numeric_items": len(item_ag),
                "numeric_positions": tot,
                "raw_agreement": "" if p_o is None else f"{p_o:.6f}",
                "marginal_chance_pe": "" if p_e is None else f"{p_e:.6f}",
                "excess_over_chance": "" if (p_o is None or p_e is None) else f"{p_o - p_e:.6f}",
                "approx_kappa": "" if approx_kappa is None else f"{approx_kappa:.6f}",
                "unique_vectors": uniq_vecs,
                "constant_items": "" if const_items is None else str(const_items),
                "c1": c.get("1", 0),
                "c2": c.get("2", 0),
                "c3": c.get("3", 0),
                "c4": c.get("4", 0),
                "c5": c.get("5", 0),
                "missing_categories": ";".join(missing_cats),
            }
        )
    write_csv(OUT / "agreement_and_distributions.csv", agree_rows)

    # 3. IPIP-50 keying imbalance
    keying_balance = {}
    for r in keying[:10]:
        t = r["trait"]
        keying_balance.setdefault(t, {"positive_items": 0, "negative_items": 0})
        if r["positive"] == "True":
            keying_balance[t]["positive_items"] = int(r["items"])
        else:
            keying_balance[t]["negative_items"] = int(r["items"])

    # 4. Separate voluntary null vs. API/truncation/invalid failure positions per model-domain
    admin_status = {r["unit"]: r["status"] for r in admins}
    miss_decomp = collections.defaultdict(lambda: {"numeric": 0, "null": 0, "infra_or_invalid": 0})
    for r in item_ratings:
        key = (r["model_id"], r["trait"])
        if r["status"] == "valid":
            if r["raw"] != "":
                miss_decomp[key]["numeric"] += 1
            else:
                miss_decomp[key]["null"] += 1
        else:
            miss_decomp[key]["infra_or_invalid"] += 1

    decomp_rows = []
    for mid, m in sorted(models.items()):
        for t in TRAITS:
            d = miss_decomp[(mid, t)]
            total = d["numeric"] + d["null"] + d["infra_or_invalid"]
            decomp_rows.append(
                {
                    "model_id": mid,
                    "model": m["model"],
                    "setting": m["setting"],
                    "trait": t,
                    "total_positions": total,
                    "numeric": d["numeric"],
                    "explicit_null": d["null"],
                    "infra_or_invalid": d["infra_or_invalid"],
                }
            )
    write_csv(OUT / "missingness_decomposition.csv", decomp_rows)

    # 5. Cohort skew and null share by setting
    cohort_stats = {}
    for setting in ("10-repeat", "5-repeat", "3-repeat"):
        cov_s = [r for r in coverage if r["setting"] == setting]
        num = sum(int(r["numeric_items"]) for r in cov_s)
        nul = sum(int(r["null_items"]) for r in cov_s)
        usable = sum(int(r["valid_sets"]) for r in cov_s)
        comp = sum(1 for r in cov_s if int(r["eligible_traits"]) == 5)
        elig_cells = sum(
            1 for r in all_profiles if r["setting"] == setting and r["eligible"] == "True"
        )
        zero_sd = sum(
            1
            for r in all_profiles
            if r["setting"] == setting and r["eligible"] == "True" and float(r["sd"]) == 0.0
        )
        cohort_stats[setting] = {
            "models": len(cov_s),
            "usable_responses": usable,
            "numeric_items": num,
            "null_items": nul,
            "null_share": round(nul / (num + nul), 4) if (num + nul) else 0.0,
            "complete_profiles": comp,
            "eligible_cells": elig_cells,
            "zero_sd_cells": zero_sd,
        }

    # 6. Ceiling rates across all 5 domains + zero-SD list + strict-parser drops
    ceilings = {}
    for t in TRAITS:
        rows_t = [r for r in all_profiles if r["trait"] == t and r["eligible"] == "True"]
        c_sum = sum(int(r["ceiling_scores"]) for r in rows_t)
        n_sum = sum(int(r["n"]) for r in rows_t)
        ceilings[t] = {"ceiling_scores": c_sum, "assessments": n_sum, "share": round(c_sum / n_sum, 4)}

    strict_dropped_by_model = collections.Counter()
    for r in all_profiles:
        if r["eligible"] == "True" and int(r["strict_n"]) < int(r["minimum_n"]):
            strict_dropped_by_model[r["model"]] += 1

    # 7. Pair stability vs. mean gap
    ev_pairs = [r for r in pair_stab if r["stability_evaluable"] == "True"]
    big_unstable = [
        r for r in ev_pairs if abs(float(r["point_difference"])) >= 0.5 and float(r["full_order_retained"]) < 0.95
    ]
    small_stable = [
        r for r in ev_pairs if abs(float(r["point_difference"])) <= 0.2 and float(r["full_order_retained"]) >= 0.95
    ]

    # 8. Ordinal dominance failures & bounded failures among complete profiles
    ord_fails = [
        {
            "model": r["model"],
            "trait": r["trait"],
            "trait_mean": float(r["trait_mean"]),
            "E_mean": float(r["E_mean"]),
            "margins": [
                float(r["cdf_margin_at_1"]),
                float(r["cdf_margin_at_2"]),
                float(r["cdf_margin_at_3"]),
                float(r["cdf_margin_at_4"]),
            ],
        }
        for r in ordinal
        if r["first_order_dominates_E"] == "False"
    ]
    bound_comp_fails = [
        r["model"]
        for r in bounded
        if r["complete_profile"] == "True" and r["all_three_guaranteed"] == "False"
    ]
    bound_incomp_pass = [
        r["model"]
        for r in bounded
        if r["complete_profile"] == "False" and r["all_three_guaranteed"] == "True"
    ]

    summary = {
        "format_recovery_total": len(rec_rows),
        "format_recovery_rules": dict(rec_norm_counts),
        "format_recovery_by_model": {k: dict(v) for k, v in sorted(rec_by_model.items())},
        "strict_parser_dropped_total": sum(strict_dropped_by_model.values()),
        "strict_parser_dropped_by_model": dict(sorted(strict_dropped_by_model.items())),
        "keying_balance": keying_balance,
        "cohort_stats": cohort_stats,
        "ceiling_rates": ceilings,
        "zero_sd_total": sum(v["zero_sd_cells"] for v in cohort_stats.values()),
        "missing_category_models": missing_cat_models,
        "evaluable_pairs": len(ev_pairs),
        "large_gap_ge_050_failing_95": len(big_unstable),
        "small_gap_le_020_passing_95": len(small_stable),
        "ordinal_failure_contrasts": ord_fails,
        "complete_profiles_failing_bounds": bound_comp_fails,
        "incomplete_profiles_passing_bounds": bound_incomp_pass,
        "all_position_total_null": sum(r["explicit_null"] for r in decomp_rows),
        "all_position_total_infra_or_invalid": sum(r["infra_or_invalid"] for r in decomp_rows),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
