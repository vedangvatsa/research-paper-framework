#!/usr/bin/env python3
"""Compute additional offline psychometric and audit metrics requested by the 52-perspective review.

Zero API calls. Preserves all frozen raw logs and prior CSV/JSON outputs.
Writes outputs to results/overall/reviewer_upgrades/.
"""

from __future__ import annotations

import collections
import csv
import json
import math
import statistics
from pathlib import Path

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

TRAIT_SHORT = {
    "Extraversion": "E",
    "Agreeableness": "A",
    "Conscientiousness": "C",
    "Emotional Stability": "ES",
    "Intellect/Imagination": "I",
}

# Pre-specified ontological item grouping based strictly on literal IPIP-50 item wording:
# - physical_chores: items referencing physical belongings, messes, chores, putting objects back (8, 18, 23, 28)
# - task_work: Conscientiousness items referencing preparation, details, order, duties, schedules, work (3, 13, 33, 38, 43, 48)
# - social_interpersonal: Extraversion & Agreeableness items referencing parties, talking, people, feelings (all E & A items)
# - affect_mood: Emotional Stability items referencing stress, worry, feeling blue, upset, mood swings, irritation (all ES items)
# - cognitive_language: Intellect/Imagination items referencing vocabulary, abstract ideas, imagination, reflection (all I items)
CONSCIENTIOUSNESS_PHYSICAL_ITEMS = {8, 18, 23, 28}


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


def quantile_linear(sorted_vals: list[float], q: float) -> float:
    """Compute inclusive linear-interpolated quantile for sorted values."""
    if not sorted_vals:
        raise ValueError("Cannot compute quantile of empty sequence")
    if len(sorted_vals) == 1:
        return sorted_vals[0]
    pos = (len(sorted_vals) - 1) * q
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return sorted_vals[lo]
    return sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (pos - lo)


def summarize_dist(vals: list[float]) -> dict[str, float | int]:
    s = sorted(vals)
    q25 = quantile_linear(s, 0.25)
    q50 = quantile_linear(s, 0.50)
    q75 = quantile_linear(s, 0.75)
    return {
        "n": len(s),
        "min": round(s[0], 6),
        "q25": round(q25, 6),
        "median": round(q50, 6),
        "q75": round(q75, 6),
        "iqr": round(q75 - q25, 6),
        "max": round(s[-1], 6),
        "mean": round(sum(s) / len(s), 6),
    }


def cronbach_alpha(matrix: list[list[float]]) -> dict[str, float | int | str | None]:
    """Compute Cronbach's alpha across observations x k items plus mean corrected item-total r."""
    n = len(matrix)
    if n < 2:
        return {"n": n, "alpha": None, "mean_item_total_r": None, "status": "insufficient_n"}
    k = len(matrix[0])
    if k < 2:
        return {"n": n, "alpha": None, "mean_item_total_r": None, "status": "insufficient_k"}

    totals = [sum(row) for row in matrix]
    total_mean = sum(totals) / n
    total_var = sum((t - total_mean) ** 2 for t in totals) / (n - 1)

    item_vars: list[float] = []
    for j in range(k):
        col = [row[j] for row in matrix]
        m = sum(col) / n
        item_vars.append(sum((x - m) ** 2 for x in col) / (n - 1))

    sum_item_vars = sum(item_vars)
    if total_var == 0.0:
        return {
            "n": n,
            "k": k,
            "alpha": None,
            "total_var": 0.0,
            "sum_item_vars": round(sum_item_vars, 6),
            "mean_item_total_r": None,
            "status": "zero_total_variance",
        }

    alpha = (k / (k - 1)) * (1.0 - (sum_item_vars / total_var))

    item_total_rs: list[float] = []
    for j in range(k):
        col = [row[j] for row in matrix]
        rest = [totals[i] - col[i] for i in range(n)]
        mx = sum(col) / n
        my = sum(rest) / n
        vx = sum((x - mx) ** 2 for x in col)
        vy = sum((y - my) ** 2 for y in rest)
        if vx > 0 and vy > 0:
            cov = sum((col[i] - mx) * (rest[i] - my) for i in range(n))
            item_total_rs.append(cov / math.sqrt(vx * vy))

    return {
        "n": n,
        "k": k,
        "alpha": round(alpha, 4),
        "total_var": round(total_var, 4),
        "sum_item_vars": round(sum_item_vars, 4),
        "mean_item_total_r": round(sum(item_total_rs) / len(item_total_rs), 4)
        if item_total_rs
        else None,
        "min_item_total_r": round(min(item_total_rs), 4) if item_total_rs else None,
        "item_total_rs": [round(x, 4) for x in item_total_rs],
        "status": "computed",
    }


def ont_category(item_id: int, trait: str) -> str:
    if trait in ("Extraversion", "Agreeableness"):
        return "social_interpersonal"
    if trait == "Emotional Stability":
        return "affect_mood"
    if trait == "Intellect/Imagination":
        return "cognitive_language"
    if item_id in CONSCIENTIOUSNESS_PHYSICAL_ITEMS:
        return "physical_belongings_chores"
    return "task_order_work"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    instrument = json.loads((ROOT / "data/instrument.json").read_text())
    items_meta = {int(x["id"]): x for x in instrument}
    trait_items = {
        t: sorted(int(x["id"]) for x in instrument if x["trait"] == t) for t in TRAITS
    }

    models = {r["model_id"]: r for r in load_csv(OVERALL / "model_configurations.csv")}
    admins = load_csv(OVERALL / "administrations.csv")
    item_ratings = load_csv(OVERALL / "item_ratings.csv")
    all_profiles = load_csv(OVERALL / "all_profiles.csv")
    coverage = load_csv(OVERALL / "coverage.csv")
    agree_prev = {
        r["model_id"]: r for r in load_csv(OUT / "agreement_and_distributions.csv")
    }
    pair_stab = load_csv(OVERALL / "deep/pair_stability.csv")
    comp_bounds = load_csv(OVERALL / "deep/completion_bounds.csv")
    prov = {r["model_id"]: r for r in load_csv(OVERALL / "request_provenance.csv")}

    # ------------------------------------------------------------------
    # 1. Exact position-level status decomposition & administration counts
    # ------------------------------------------------------------------
    admin_status_counts = collections.Counter(r["status"] for r in admins)
    truncated_by_model = collections.Counter(
        r["model"] for r in admins if r["status"] == "truncated"
    )
    http_err_by_model = collections.Counter(
        r["model"] for r in admins if r["status"] == "http_error"
    )
    format_err_by_model = collections.Counter(
        r["model"] for r in admins if r["status"] == "format_failure"
    )

    pos_status_counts = collections.Counter()
    by_model_valid_numeric: dict[str, list[int]] = collections.defaultdict(list)
    by_model_item_raw: dict[str, dict[int, list[int]]] = collections.defaultdict(
        lambda: collections.defaultdict(list)
    )
    by_model_item_app: dict[str, dict[int, list[int]]] = collections.defaultdict(
        lambda: collections.defaultdict(list)
    )
    # unit -> item_id -> keyed score (float)
    by_unit_keyed: dict[str, dict[int, float]] = collections.defaultdict(dict)
    by_unit_model: dict[str, str] = {}
    by_unit_status: dict[str, str] = {r["unit"]: r["status"] for r in admins}

    for r in item_ratings:
        st = r["status"]
        mid = r["model_id"]
        it = int(r["item"])
        by_unit_model[r["unit"]] = mid
        if st == "valid":
            if r["raw"] != "":
                pos_status_counts["numeric"] += 1
                raw_v = int(r["raw"])
                by_model_valid_numeric[mid].append(raw_v)
                by_model_item_raw[mid][it].append(raw_v)
                by_model_item_app[mid][it].append(1)
                by_unit_keyed[r["unit"]][it] = float(r["keyed"])
            else:
                pos_status_counts["explicit_null"] += 1
                by_model_item_app[mid][it].append(0)
        else:
            pos_status_counts[st] += 1

    # ------------------------------------------------------------------
    # 2. Weighted ordinal agreement, applicability agreement, & response styles
    # ------------------------------------------------------------------
    extended_agree_rows = []
    po_vals, pe_vals, kappa_vals = [], [], []
    po_lin_vals, kappa_lin_vals = [], []
    po_quad_vals, kappa_quad_vals = [], []
    app_ag_vals, ers_vals, mrs_vals, hi_vals, lo_vals = [], [], [], [], []
    complete_model_ids = sorted(
        r["model_id"] for r in coverage if int(r["eligible_traits"]) == 5
    )

    for mid in sorted(models):
        m = models[mid]
        prev = agree_prev[mid]
        raws = by_model_valid_numeric[mid]
        tot = len(raws)
        counts = collections.Counter(raws)

        # Weighted numeric pairwise agreement on items with >=2 numeric ratings
        lin_item_ag = []
        quad_item_ag = []
        for it, vals in by_model_item_raw[mid].items():
            n = len(vals)
            if n < 2:
                continue
            pairs = n * (n - 1) / 2
            lin_sum = sum(
                1.0 - abs(vals[i] - vals[j]) / 4.0
                for i in range(n)
                for j in range(i + 1, n)
            )
            quad_sum = sum(
                1.0 - ((vals[i] - vals[j]) / 4.0) ** 2
                for i in range(n)
                for j in range(i + 1, n)
            )
            lin_item_ag.append(lin_sum / pairs)
            quad_item_ag.append(quad_sum / pairs)

        po_lin = sum(lin_item_ag) / len(lin_item_ag) if lin_item_ag else None
        po_quad = sum(quad_item_ag) / len(quad_item_ag) if quad_item_ag else None

        pe_lin = pe_quad = None
        kappa_lin = kappa_quad = None
        if tot > 0:
            probs = {k: counts.get(k, 0) / tot for k in range(1, 6)}
            pe_lin = sum(
                probs[u] * probs[v] * (1.0 - abs(u - v) / 4.0)
                for u in range(1, 6)
                for v in range(1, 6)
            )
            pe_quad = sum(
                probs[u] * probs[v] * (1.0 - ((u - v) / 4.0) ** 2)
                for u in range(1, 6)
                for v in range(1, 6)
            )
            if po_lin is not None and pe_lin < 1.0:
                kappa_lin = (po_lin - pe_lin) / (1.0 - pe_lin)
            if po_quad is not None and pe_quad < 1.0:
                kappa_quad = (po_quad - pe_quad) / (1.0 - pe_quad)

        # Applicability agreement (1 = numeric, 0 = explicit null) across valid runs
        app_ag_list = []
        app_all = []
        for it, avals in by_model_item_app[mid].items():
            app_all.extend(avals)
            n = len(avals)
            if n >= 2:
                pairs = n * (n - 1) / 2
                eq = sum(
                    1
                    for i in range(n)
                    for j in range(i + 1, n)
                    if avals[i] == avals[j]
                )
                app_ag_list.append(eq / pairs)
        po_app = sum(app_ag_list) / len(app_ag_list) if app_ag_list else None
        pe_app = kappa_app = None
        if app_all:
            p1 = sum(app_all) / len(app_all)
            p0 = 1.0 - p1
            pe_app = p1 * p1 + p0 * p0
            if po_app is not None and pe_app < 1.0:
                kappa_app = (po_app - pe_app) / (1.0 - pe_app)

        ers = (counts.get(1, 0) + counts.get(5, 0)) / tot if tot else None
        mrs = counts.get(3, 0) / tot if tot else None
        high_end = (counts.get(4, 0) + counts.get(5, 0)) / tot if tot else None
        low_end = (counts.get(1, 0) + counts.get(2, 0)) / tot if tot else None
        raw_mean = sum(raws) / tot if tot else None
        raw_sd = statistics.stdev(raws) if tot >= 2 else None

        if prev["raw_agreement"] != "":
            po_vals.append(float(prev["raw_agreement"]))
        if prev["marginal_chance_pe"] != "":
            pe_vals.append(float(prev["marginal_chance_pe"]))
        if prev["approx_kappa"] != "":
            kappa_vals.append(float(prev["approx_kappa"]))
        if po_lin is not None:
            po_lin_vals.append(po_lin)
        if kappa_lin is not None:
            kappa_lin_vals.append(kappa_lin)
        if po_quad is not None:
            po_quad_vals.append(po_quad)
        if kappa_quad is not None:
            kappa_quad_vals.append(kappa_quad)
        if po_app is not None:
            app_ag_vals.append(po_app)
        if tot >= 30:
            ers_vals.append(ers)
            mrs_vals.append(mrs)
            hi_vals.append(high_end)
            lo_vals.append(low_end)

        extended_agree_rows.append(
            {
                "model_id": mid,
                "model": m["model"],
                "setting": m["setting"],
                "valid_runs": prev["valid_runs"],
                "numeric_positions": tot,
                "raw_agreement": prev["raw_agreement"],
                "marginal_chance_pe": prev["marginal_chance_pe"],
                "approx_kappa": prev["approx_kappa"],
                "weighted_po_linear": "" if po_lin is None else f"{po_lin:.6f}",
                "weighted_kappa_linear": "" if kappa_lin is None else f"{kappa_lin:.6f}",
                "weighted_po_quad": "" if po_quad is None else f"{po_quad:.6f}",
                "weighted_kappa_quad": "" if kappa_quad is None else f"{kappa_quad:.6f}",
                "applicability_po": "" if po_app is None else f"{po_app:.6f}",
                "applicability_kappa": "" if kappa_app is None else f"{kappa_app:.6f}",
                "ers_1_or_5_share": "" if ers is None else f"{ers:.6f}",
                "mrs_3_share": "" if mrs is None else f"{mrs:.6f}",
                "endorse_4_or_5_share": "" if high_end is None else f"{high_end:.6f}",
                "disagree_1_or_2_share": "" if low_end is None else f"{low_end:.6f}",
                "raw_mean": "" if raw_mean is None else f"{raw_mean:.6f}",
                "raw_sd": "" if raw_sd is None else f"{raw_sd:.6f}",
                "missing_categories": prev["missing_categories"],
            }
        )
    write_csv(OUT / "extended_agreement_and_styles.csv", extended_agree_rows)

    # ------------------------------------------------------------------
    # 3. CTT Cronbach's alpha:
    #    (a) Cross-model internal consistency across complete-profile item means
    #    (b) Within-model run-to-run internal consistency for complete domain runs
    # ------------------------------------------------------------------
    by_model_trait_mean: dict[str, dict[str, float]] = collections.defaultdict(dict)
    by_model_trait_sd: dict[str, dict[str, float | None]] = collections.defaultdict(dict)
    for r in all_profiles:
        if r["eligible"] == "True":
            by_model_trait_mean[r["model_id"]][r["trait"]] = float(r["mean"])
            by_model_trait_sd[r["model_id"]][r["trait"]] = (
                float(r["sd"]) if r["sd"] != "" else None
            )

    # Item keyed means per model (from valid numeric ratings)
    by_model_item_keyed_means: dict[str, dict[int, float]] = collections.defaultdict(dict)
    for mid in sorted(models):
        for it in range(1, 51):
            vals = []
            pos = items_meta[it]["positive"]
            for u, umap in by_unit_keyed.items():
                if by_unit_model[u] == mid and it in umap:
                    vals.append(umap[it])
            if vals:
                by_model_item_keyed_means[mid][it] = sum(vals) / len(vals)

    cross_model_ctt = {}
    for t in TRAITS:
        t_its = trait_items[t]
        mat_22 = [
            [by_model_item_keyed_means[mid][it] for it in t_its]
            for mid in complete_model_ids
            if all(it in by_model_item_keyed_means[mid] for it in t_its)
        ]
        # Also across ALL models that have an observed mean for all 10 items in trait t
        all_complete_mids_t = sorted(
            mid
            for mid in models
            if all(it in by_model_item_keyed_means[mid] for it in t_its)
        )
        mat_all = [
            [by_model_item_keyed_means[mid][it] for it in t_its]
            for mid in all_complete_mids_t
        ]
        res_22 = cronbach_alpha(mat_22)
        res_all = cronbach_alpha(mat_all)
        res_22["item_ids"] = t_its
        res_22["flagged_low_or_neg_items"] = [
            {
                "item": t_its[idx],
                "text": items_meta[t_its[idx]]["text"],
                "positive": items_meta[t_its[idx]]["positive"],
                "corrected_item_total_r": res_22["item_total_rs"][idx],
            }
            for idx in range(len(t_its))
            if res_22["item_total_rs"] is not None
            and res_22["item_total_rs"][idx] < 0.25
        ]
        cross_model_ctt[t] = {
            "complete_22_models": res_22,
            "all_models_with_10_item_means": {
                k: v for k, v in res_all.items() if k != "item_total_rs"
            },
        }

    # Within-model run-to-run Cronbach's alpha on complete domain administrations
    within_rows = []
    within_alphas_computable = []
    within_alphas_zero_var = 0
    for mid in sorted(models):
        m = models[mid]
        units = sorted(u for u, m_id in by_unit_model.items() if m_id == mid and by_unit_status[u] == "valid")
        for t in TRAITS:
            t_its = trait_items[t]
            comp_runs = [
                [by_unit_keyed[u][it] for it in t_its]
                for u in units
                if all(it in by_unit_keyed[u] for it in t_its)
            ]
            if len(comp_runs) < 3:
                continue
            c_res = cronbach_alpha(comp_runs)
            if c_res["status"] == "zero_total_variance":
                within_alphas_zero_var += 1
            elif c_res["alpha"] is not None:
                within_alphas_computable.append(float(c_res["alpha"]))
            within_rows.append(
                {
                    "model_id": mid,
                    "model": m["model"],
                    "setting": m["setting"],
                    "trait": t,
                    "complete_runs": len(comp_runs),
                    "alpha": "" if c_res["alpha"] is None else c_res["alpha"],
                    "mean_item_total_r": "" if c_res["mean_item_total_r"] is None else c_res["mean_item_total_r"],
                    "status": c_res["status"],
                }
            )
    write_csv(OUT / "ctt_within_model_reliability.csv", within_rows)

    # ------------------------------------------------------------------
    # 4. Separated completion bounds: null-only (valid runs) vs total missingness
    # ------------------------------------------------------------------
    valid_run_counts_by_model = collections.Counter(
        r["model_id"] for r in admins if r["status"] == "valid"
    )
    sep_rows = []
    by_model_sep: dict[str, dict[str, dict]] = collections.defaultdict(dict)
    for r in comp_bounds:
        mid = r["model_id"]
        t = r["trait"]
        pos = int(r["positions"])
        known = int(r["known_numeric"])
        ex_null = int(r["explicit_null"])
        unobs_fail = int(r["unobserved_failed"])
        ksum = int(r["known_sum"])

        valid_runs = valid_run_counts_by_model[mid]
        valid_pos = valid_runs * 10
        assert valid_pos == known + ex_null, f"Mismatch {mid} {t}: {valid_pos} vs {known}+{ex_null}"

        if valid_pos > 0:
            null_only_lo = (ksum + 1 * ex_null) / valid_pos
            null_only_hi = (ksum + 5 * ex_null) / valid_pos
            null_only_w = null_only_hi - null_only_lo
        else:
            null_only_lo = null_only_hi = null_only_w = None

        row = {
            "model_id": mid,
            "model": r["model"],
            "trait": t,
            "planned_positions": pos,
            "valid_run_positions": valid_pos,
            "known_numeric": known,
            "explicit_null": ex_null,
            "unobserved_failed": unobs_fail,
            "null_only_lower": "" if null_only_lo is None else round(null_only_lo, 4),
            "null_only_upper": "" if null_only_hi is None else round(null_only_hi, 4),
            "null_only_width": "" if null_only_w is None else round(null_only_w, 4),
            "total_lower": round(float(r["lower"]), 4),
            "total_upper": round(float(r["upper"]), 4),
            "total_width": round(float(r["width"]), 4),
        }
        sep_rows.append(row)
        by_model_sep[mid][t] = row
    write_csv(OUT / "separated_completion_bounds.csv", sep_rows)

    # Check A>E, C>E, I>E under null-only valid-run bounds vs total planned-grid bounds
    null_only_guarantees = {
        "evaluated_models_with_valid_runs": 0,
        "A_gt_E": 0,
        "C_gt_E": 0,
        "I_gt_E": 0,
        "ES_gt_E": 0,
        "all_three_A_C_I_gt_E": 0,
        "models_failing_null_only_all_three": [],
        "models_passing_null_only_all_three_failing_total": [],
    }
    for mid in sorted(models):
        b = by_model_sep[mid]
        if any(b[t]["null_only_lower"] == "" for t in TRAITS):
            continue
        null_only_guarantees["evaluated_models_with_valid_runs"] += 1
        e_hi_n = float(b["Extraversion"]["null_only_upper"])
        a_ok = float(b["Agreeableness"]["null_only_lower"]) > e_hi_n
        c_ok = float(b["Conscientiousness"]["null_only_lower"]) > e_hi_n
        i_ok = float(b["Intellect/Imagination"]["null_only_lower"]) > e_hi_n
        es_ok = float(b["Emotional Stability"]["null_only_lower"]) > e_hi_n
        null_only_guarantees["A_gt_E"] += int(a_ok)
        null_only_guarantees["C_gt_E"] += int(c_ok)
        null_only_guarantees["I_gt_E"] += int(i_ok)
        null_only_guarantees["ES_gt_E"] += int(es_ok)
        all3_n = a_ok and c_ok and i_ok
        if all3_n:
            null_only_guarantees["all_three_A_C_I_gt_E"] += 1
        else:
            null_only_guarantees["models_failing_null_only_all_three"].append(models[mid]["model"])

        e_hi_t = float(b["Extraversion"]["total_upper"])
        all3_t = (
            float(b["Agreeableness"]["total_lower"]) > e_hi_t
            and float(b["Conscientiousness"]["total_lower"]) > e_hi_t
            and float(b["Intellect/Imagination"]["total_lower"]) > e_hi_t
        )
        if all3_n and not all3_t:
            null_only_guarantees["models_passing_null_only_all_three_failing_total"].append(
                models[mid]["model"]
            )

    # ------------------------------------------------------------------
    # 5. Ontological item grouping vs explicit null rate (10-repeat valid items)
    # ------------------------------------------------------------------
    cat_stats = collections.defaultdict(
        lambda: {"items": 0, "valid_pos": 0, "null_pos": 0, "numeric_pos": 0, "item_null_rates": []}
    )
    ten_repeat_valid_by_item = collections.defaultdict(lambda: {"num": 0, "nul": 0})
    all_valid_by_item = collections.defaultdict(lambda: {"num": 0, "nul": 0})
    admin_setting = {r["unit"]: r["setting"] for r in admins}

    for r in item_ratings:
        if r["status"] != "valid":
            continue
        it = int(r["item"])
        key = "num" if r["raw"] != "" else "nul"
        all_valid_by_item[it][key] += 1
        if admin_setting[r["unit"]] == "10-repeat":
            ten_repeat_valid_by_item[it][key] += 1

    ont_item_rows = []
    for it in range(1, 51):
        meta = items_meta[it]
        cat = ont_category(it, meta["trait"])
        s10 = ten_repeat_valid_by_item[it]
        t10 = s10["num"] + s10["nul"]
        rate10 = s10["nul"] / t10 if t10 else 0.0
        s_all = all_valid_by_item[it]
        t_all = s_all["num"] + s_all["nul"]
        rate_all = s_all["nul"] / t_all if t_all else 0.0

        cat_stats[cat]["items"] += 1
        cat_stats[cat]["valid_pos"] += t10
        cat_stats[cat]["null_pos"] += s10["nul"]
        cat_stats[cat]["numeric_pos"] += s10["num"]
        cat_stats[cat]["item_null_rates"].append(rate10)
        ont_item_rows.append(
            {
                "item": it,
                "trait": meta["trait"],
                "positive": meta["positive"],
                "ontology_category": cat,
                "text": meta["text"],
                "ten_repeat_valid_positions": t10,
                "ten_repeat_null": s10["nul"],
                "ten_repeat_null_rate": round(rate10, 6),
                "all_valid_positions": t_all,
                "all_valid_null": s_all["nul"],
                "all_valid_null_rate": round(rate_all, 6),
            }
        )
    write_csv(OUT / "ontological_item_missingness.csv", ont_item_rows)

    ont_summary = {}
    for cat, d in sorted(cat_stats.items()):
        ont_summary[cat] = {
            "items": d["items"],
            "ten_repeat_valid_positions": d["valid_pos"],
            "ten_repeat_null_positions": d["null_pos"],
            "ten_repeat_mean_null_pct": round(100.0 * d["null_pos"] / d["valid_pos"], 2),
            "item_null_pct_dist": {
                k: round(v * 100.0, 2) if k in ("min", "q25", "median", "q75", "iqr", "max", "mean") else v
                for k, v in summarize_dist(d["item_null_rates"]).items()
            },
        }

    # Within-Conscientiousness Mann-Whitney / exact separation check: physical (8,18,23,28) vs task (3,13,33,38,43,48)
    phys_rates = [r["ten_repeat_null_rate"] for r in ont_item_rows if r["ontology_category"] == "physical_belongings_chores"]
    task_rates = [r["ten_repeat_null_rate"] for r in ont_item_rows if r["ontology_category"] == "task_order_work"]

    # ------------------------------------------------------------------
    # 6. Pair-stability exact tie statistics & extremes
    # ------------------------------------------------------------------
    ev_pairs = [r for r in pair_stab if r["stability_evaluable"] == "True"]
    tie_rates = [int(r["tied"]) / int(r["cartesian_pairs"]) for r in ev_pairs]
    zero_tie_pairs = sum(1 for r in ev_pairs if int(r["tied"]) == 0)
    below_45_pairs = sorted(
        [
            {
                "setting": r["setting"],
                "trait": r["trait"],
                "left": r["left"],
                "right": r["right"],
                "point_difference": round(float(r["point_difference"]), 4),
                "full_order_retained": round(float(r["full_order_retained"]), 4),
                "tied": int(r["tied"]),
                "cartesian_pairs": int(r["cartesian_pairs"]),
            }
            for r in ev_pairs
            if float(r["full_order_retained"]) < 0.45
        ],
        key=lambda x: x["full_order_retained"],
    )

    # ------------------------------------------------------------------
    # 7. Complete 22-profile Appendix Table A1 dataset
    # ------------------------------------------------------------------
    agree_ext_map = {r["model_id"]: r for r in extended_agree_rows}
    cov_map = {r["model_id"]: r for r in coverage}
    table_a1_rows = []
    setting_order = {"10-repeat": 0, "5-repeat": 1, "3-repeat": 2}
    sorted_comp_mids = sorted(
        complete_model_ids,
        key=lambda mid: (setting_order[models[mid]["setting"]], mid),
    )
    for mid in sorted_comp_mids:
        m = models[mid]
        ag = agree_ext_map[mid]
        means = by_model_trait_mean[mid]
        sds = by_model_trait_sd[mid]
        table_a1_rows.append(
            {
                "model_id": mid,
                "model": m["model"],
                "developer": m["developer"],
                "setting": m["setting"],
                "valid_sets": cov_map[mid]["valid_sets"],
                "E_mean": round(means["Extraversion"], 2),
                "E_sd": round(sds["Extraversion"], 2),
                "A_mean": round(means["Agreeableness"], 2),
                "A_sd": round(sds["Agreeableness"], 2),
                "C_mean": round(means["Conscientiousness"], 2),
                "C_sd": round(sds["Conscientiousness"], 2),
                "ES_mean": round(means["Emotional Stability"], 2),
                "ES_sd": round(sds["Emotional Stability"], 2),
                "I_mean": round(means["Intellect/Imagination"], 2),
                "I_sd": round(sds["Intellect/Imagination"], 2),
                "Po_pct": round(float(ag["raw_agreement"]) * 100.0, 1),
                "kappa": round(float(ag["approx_kappa"]), 2) if ag["approx_kappa"] != "" else None,
                "kappa_w_lin": round(float(ag["weighted_kappa_linear"]), 2) if ag["weighted_kappa_linear"] != "" else None,
                "ers_pct": round(float(ag["ers_1_or_5_share"]) * 100.0, 1),
            }
        )
    write_csv(OUT / "table_a1_complete_profiles.csv", table_a1_rows)

    # HTTP 429 retry count check from request_provenance
    retry_429_summary = {
        "total_main_requests": sum(int(r["request_records"]) for r in prov.values()),
        "models_with_retries": [
            {
                "model_id": mid,
                "model": r["model"],
                "main_administrations": int(r["main_administrations"]),
                "request_records": int(r["request_records"]),
            }
            for mid, r in sorted(prov.items())
            if int(r["request_records"]) > int(r["main_administrations"])
        ],
    }

    summary = {
        "planned_positions": len(item_ratings),
        "administration_statuses": dict(admin_status_counts),
        "truncated_by_model": dict(truncated_by_model),
        "http_error_by_model": dict(http_err_by_model),
        "format_failure_by_model": dict(format_err_by_model),
        "position_statuses": dict(pos_status_counts),
        "agreement_distributions": {
            "raw_agreement_po": summarize_dist(po_vals),
            "marginal_chance_pe": summarize_dist(pe_vals),
            "approx_kappa": summarize_dist(kappa_vals),
            "weighted_po_linear": summarize_dist(po_lin_vals),
            "weighted_kappa_linear": summarize_dist(kappa_lin_vals),
            "weighted_po_quad": summarize_dist(po_quad_vals),
            "weighted_kappa_quad": summarize_dist(kappa_quad_vals),
            "applicability_po": summarize_dist(app_ag_vals),
            "ers_1_or_5_models_ge30": summarize_dist(ers_vals),
            "mrs_3_models_ge30": summarize_dist(mrs_vals),
            "endorse_4_or_5_models_ge30": summarize_dist(hi_vals),
            "disagree_1_or_2_models_ge30": summarize_dist(lo_vals),
        },
        "cross_model_ctt_alpha": cross_model_ctt,
        "within_model_ctt_summary": {
            "total_evaluated_cells_ge3_runs": len(within_rows),
            "zero_variance_cells": within_alphas_zero_var,
            "computable_alpha_cells": len(within_alphas_computable),
            "computable_alpha_dist": summarize_dist(within_alphas_computable),
            "negative_alpha_cells": sum(1 for a in within_alphas_computable if a < 0),
        },
        "null_only_vs_total_bounds": null_only_guarantees,
        "ontological_item_missingness": {
            "categories": ont_summary,
            "conscientiousness_physical_items": {
                "items": sorted(CONSCIENTIOUSNESS_PHYSICAL_ITEMS),
                "min_pct": round(min(phys_rates) * 100.0, 2),
                "max_pct": round(max(phys_rates) * 100.0, 2),
                "mean_pct": round(sum(phys_rates) * 100.0 / len(phys_rates), 2),
            },
            "conscientiousness_task_items": {
                "items": sorted(set(trait_items["Conscientiousness"]) - CONSCIENTIOUSNESS_PHYSICAL_ITEMS),
                "min_pct": round(min(task_rates) * 100.0, 2),
                "max_pct": round(max(task_rates) * 100.0, 2),
                "mean_pct": round(sum(task_rates) * 100.0 / len(task_rates), 2),
            },
        },
        "pair_stability_ties": {
            "evaluable_pairs": len(ev_pairs),
            "zero_tie_pairs": zero_tie_pairs,
            "tie_share_dist": summarize_dist(tie_rates),
            "pairs_below_45_pct_count": len(below_45_pairs),
            "pairs_below_45_pct": below_45_pairs,
        },
        "complete_profiles_count": len(table_a1_rows),
        "request_provenance": retry_429_summary,
    }
    (OUT / "review_52_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
