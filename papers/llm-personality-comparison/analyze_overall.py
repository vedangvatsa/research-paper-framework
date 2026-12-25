#!/usr/bin/env python3
"""Reconstruct and describe all retained main questionnaire observations."""

import argparse
import hashlib
import itertools
import json
import math
import statistics
from collections import Counter, defaultdict

from api_support import ROOT, now, write_json
from analyze_results import write_csv
from collect import extract
from modern_io import normalized_response
from scoring import TRAITS, score, validate
from closing_brace_recovery import recover
from reporting import rounded

OUT = ROOT / "results/overall"
ABBR = dict(zip(TRAITS, ("E", "A", "C", "ES", "I")))
BATCHES = (("original", "data", 10), ("extension", "data/revision_v2", 10), ("modern", "data/modern", 5),
           ("frontier", "data/frontier", 3), ("affordable", "data/affordable_additions", 3))


def load(path):
    return json.loads(path.read_text())


def cutoff(planned, fraction=.5):
    return max(3, math.ceil(planned * fraction))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--figure", action="store_true")
    args = parser.parse_args()
    items = load(ROOT / "data/instrument.json")
    models, administrations, item_rows, domain_rows, maps, candidates = [], [], [], [], {}, {}
    shared_prompt = load(ROOT / "data/modern/frozen_manifest.json")["prompt"]
    for batch, relative, planned in BATCHES:
        folder = ROOT / relative
        manifest = load(folder / "frozen_manifest.json")
        modern = batch not in ("original", "extension")
        for name, digest in manifest["hashes" if modern else "file_sha256"].items():
            path = folder / "protocol_at_freeze.md" if name.endswith("protocol.md") else ROOT / name
            assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, name
        by_id = {model["id"]: model for model in manifest["models"]}
        for model in by_id.values():
            prompt = manifest["prompt"] if modern else model["payload"]["messages"][0]["content"]
            assert prompt == shared_prompt, "Cohort questionnaire prompts differ"
            info = {"model_id": model["id"], "model": model["label"], "developer": model["developer"],
                    "api_id": model["model"], "batch": batch, "setting": f"{planned}-repeat",
                    "planned": planned, "minimum_n": cutoff(planned), "config": model}
            models.append(info)
        roster = manifest["models"] if batch == "original" else load(folder / "candidates.json")["models"]
        for model in roster:
            assert model["id"] not in candidates, "Repeated candidate ID"
            candidates[model["id"]] = {"model_id": model["id"], "model": model["label"], "developer": model["developer"], "batch": batch, "api_id": model["model"]}
        assert {p.stem for p in (folder / "runs").glob("main-*.json")} == {entry["unit"] for entry in manifest["schedule"]}
        for entry in manifest["schedule"]:
            run = load(folder / "runs" / (entry["unit"] + ".json"))
            terminal = run["terminal_unit" if modern else "terminal_attempt_id"]
            attempt = load(folder / "attempts" / (terminal + ".json"))
            model = by_id[entry["model_id"]]
            response = attempt.get("response", {})
            if response.get("status") == 200 and not response.get("data", {}).get("error"):
                if modern:
                    answer = normalized_response(response, model["service"])
                    text, finish = answer["text"], answer["finish"]
                else:
                    text, finish, _, _ = extract(response, model["service"])
                parsed = recover(text, finish)
                strict = validate(text, finish)
            else:
                parsed = {"status": run["validation"]["status"], "ratings": None, "recovered": False}
                strict = {"status": parsed["status"], "ratings": None}
            ratings = parsed["ratings"]
            assert entry["unit"] not in maps
            maps[entry["unit"]] = ratings
            calculated = score(ratings, items)
            strict_scores = score(strict["ratings"], items)
            administrations.append({"unit": entry["unit"], "model_id": model["id"], "model": model["label"], "batch": batch,
                "setting": f"{planned}-repeat", "repetition": entry["repetition"],
                "status": parsed["status"], "format_recovered": parsed.get("recovered", False),
                "numeric_items": sum(v is not None for v in ratings.values()) if ratings else 0,
                "null_items": sum(v is None for v in ratings.values()) if ratings else None,
                "source_attempt": str((folder / "attempts" / (terminal + ".json")).relative_to(ROOT))})
            for item in items:
                value = ratings[str(item["id"])] if ratings else None
                item_rows.append({"unit": entry["unit"], "model_id": model["id"], "item": item["id"], "trait": item["trait"],
                                  "raw": value, "keyed": value if value is None or item["positive"] else 6 - value,
                                  "status": parsed["status"]})
            for trait in TRAITS:
                domain_rows.append({"unit": entry["unit"], "model_id": model["id"], "trait": trait,
                                    "mean": calculated[trait]["mean"], "strict_mean": strict_scores[trait]["mean"]})
    assert len({m["model_id"] for m in models}) == len(models)
    canonical_ids = [m["api_id"].removeprefix("openai/").removeprefix("google/").removeprefix("cohere/") for m in models]
    assert len(set(canonical_ids)) == len(models), "Repeated requested model identity"
    profiles, coverage, agreement = [], [], []
    for model in models:
        mid = model["model_id"]
        records = [row for row in administrations if row["model_id"] == mid]
        assert len(records) == model["planned"]
        count = {k: model[k] for k in ("model_id", "model", "developer", "batch", "setting", "planned", "minimum_n")}
        count.update({"valid_sets": sum(r["status"] == "valid" for r in records), "numeric_items": sum(r["numeric_items"] for r in records),
                      "null_items": sum(r["null_items"] or 0 for r in records), "all_null_sets": sum(r["null_items"] == 50 for r in records)})
        for trait in TRAITS:
            values = [r["mean"] for r in domain_rows if r["model_id"] == mid and r["trait"] == trait and r["mean"] is not None]
            strict_values = [r["strict_mean"] for r in domain_rows if r["model_id"] == mid and r["trait"] == trait and r["strict_mean"] is not None]
            profiles.append({"model_id": mid, "model": model["model"], "developer": model["developer"], "setting": model["setting"],
                "trait": trait, "planned": model["planned"], "minimum_n": model["minimum_n"], "n": len(values),
                "mean": statistics.mean(values) if values else None, "sd": statistics.stdev(values) if len(values) > 1 else None,
                "minimum": min(values) if values else None, "maximum": max(values) if values else None,
                "eligible": len(values) >= model["minimum_n"], "strict_n": len(strict_values),
                "strict_mean": statistics.mean(strict_values) if strict_values else None,
                "ceiling_scores": sum(value == 5 for value in values)})
            count[ABBR[trait]] = len(values)
        count["eligible_traits"] = sum(p["eligible"] for p in profiles if p["model_id"] == mid)
        coverage.append(count)
        item_agreement, applicability, supports = [], [], []
        valid_maps = [maps[r["unit"]] for r in records if maps[r["unit"]] is not None]
        for i in range(1, 51):
            values = [m[str(i)] for m in valid_maps if m[str(i)] is not None]
            pairs = list(itertools.combinations(values, 2))
            if pairs:
                item_agreement.append(sum(a == b for a, b in pairs) / len(pairs))
                supports.append(i)
            pairs = list(itertools.combinations([m[str(i)] is not None for m in valid_maps], 2))
            if pairs:
                applicability.append(sum(a == b for a, b in pairs) / len(pairs))
        agreement.append({"model_id": mid, "model": model["model"], "valid_sets": len(valid_maps), "repeated_numeric_items": len(supports),
                          "numeric_agreement": statistics.mean(item_agreement) if item_agreement else None,
                          "applicability_agreement": statistics.mean(applicability) if applicability else None,
                          "item_ids": ";".join(map(str, supports))})
    eligible = [p for p in profiles if p["eligible"]]
    lookup = {(p["model_id"], p["trait"]): p for p in profiles}
    full = [m for m in models if all(lookup[(m["model_id"], t)]["eligible"] for t in TRAITS)]
    joint = []
    for model in models:
        complete_maps = [maps[r["unit"]] for r in administrations if r["model_id"] == model["model_id"] and
                         maps[r["unit"]] is not None and all(value is not None for value in maps[r["unit"]].values())]
        if len(complete_maps) >= model["minimum_n"]:
            joint_means = {trait: statistics.mean(score(ratings, items)[trait]["mean"] for ratings in complete_maps) for trait in TRAITS}
            joint.append({"model_id": model["model_id"], "model": model["model"], "n": len(complete_maps),
                          **joint_means, "pattern": all(joint_means[t] > joint_means[TRAITS[0]] for t in (TRAITS[1], TRAITS[2], TRAITS[4]))})
    domains, sensitivity, settings = [], [], []
    for trait in TRAITS:
        cells = [p for p in eligible if p["trait"] == trait]
        values = [p["mean"] for p in cells]
        q = statistics.quantiles(values, n=4, method="inclusive")
        domains.append({"trait": trait, "models": len(cells), "median": statistics.median(values), "q1": q[0], "q3": q[2],
                        "minimum_mean": min(values), "maximum_mean": max(values), "range": max(values) - min(values),
                        "median_sd": statistics.median(p["sd"] for p in cells), "domain_scores": sum(p["n"] for p in cells),
                        "ceiling_scores": sum(p["ceiling_scores"] for p in cells)})
        for setting in ("10-repeat", "5-repeat", "3-repeat"):
            part = [p for p in cells if p["setting"] == setting]
            settings.append({"setting": setting, "trait": trait, "models": len(part),
                             "median": statistics.median(p["mean"] for p in part) if part else None})
        for fraction in (.4, .5, .6, .8, 1):
            part = [p for p in profiles if p["trait"] == trait and p["n"] >= cutoff(p["planned"], fraction)]
            sensitivity.append({"trait": trait, "required_fraction": fraction, "minimum_observations": 3, "models": len(part),
                                "median": statistics.median(p["mean"] for p in part),
                                "range": max(p["mean"] for p in part) - min(p["mean"] for p in part),
                                "model_ids": ";".join(p["model_id"] for p in part)})
    missing = [{"item": item["id"], "text": item["text"], "trait": item["trait"],
                "nulls": sum(m[str(item["id"])] is None for m in maps.values() if m is not None),
                "valid_sets": sum(m is not None for m in maps.values())} for item in items]
    cohorts = []
    for setting in ("10-repeat", "5-repeat", "3-repeat"):
        group = [m for m in models if m["setting"] == setting]
        records = [r for r in administrations if r["setting"] == setting]
        cohorts.append({"setting": setting, "models": len(group), "planned_per_model": group[0]["planned"], "attempts": len(records),
                        "valid_sets": sum(r["status"] == "valid" for r in records), "format_recovered": sum(r["format_recovered"] for r in records)})
    tested_ids = {m["model_id"] for m in models}
    all_candidates = []
    for mid, candidate in sorted(candidates.items()):
        cov = next((row for row in coverage if row["model_id"] == mid), None)
        all_candidates.append({**candidate, "main_tested": mid in tested_ids, "planned": cov["planned"] if cov else 0,
                               "eligible_traits": cov["eligible_traits"] if cov else 0})
    summary = {"analyzed_at": now(), "screened_configurations": len(candidates), "main_configurations": len(models),
               "developer_labels": sorted({m["developer"] for m in models}), "main_attempts": len(administrations),
               "statuses": dict(Counter(r["status"] for r in administrations)), "usable_sets": sum(m is not None for m in maps.values()),
               "numeric_ratings": sum(r["raw"] is not None for r in item_rows),
               "null_ratings": sum(r["raw"] is None and r["status"] == "valid" for r in item_rows),
               "format_recovered_sets": sum(r["format_recovered"] for r in administrations),
               "complete_domain_scores": sum(r["mean"] is not None for r in domain_rows), "reported_trait_estimates": len(eligible),
               "reported_domain_scores": sum(p["n"] for p in eligible), "complete_profiles": len(full),
               "models_with_any_estimate": len({p["model_id"] for p in eligible}),
               "complete_profile_pattern_count": sum(all(lookup[(m["model_id"], t)]["mean"] > lookup[(m["model_id"], TRAITS[0])]["mean"] for t in (TRAITS[1], TRAITS[2], TRAITS[4])) for m in full),
               "complete_profile_ids": [m["model_id"] for m in full],
               "complete_profile_pattern_exceptions": [{"model": m["model"], "means": {t: lookup[(m["model_id"], t)]["mean"] for t in TRAITS}}
                   for m in full if not all(lookup[(m["model_id"], t)]["mean"] > lookup[(m["model_id"], TRAITS[0])]["mean"] for t in (TRAITS[1], TRAITS[2], TRAITS[4]))],
               "strict_parser_reported_pairs": sum(p["strict_n"] >= p["minimum_n"] for p in profiles),
               "setup_only_candidates": [c for c in all_candidates if not c["main_tested"]], "settings": cohorts,
               "shared_prompt_sha256": hashlib.sha256(shared_prompt.encode()).hexdigest(),
               "reported_agreement_min": min(r["numeric_agreement"] for r in agreement if r["numeric_agreement"] is not None),
               "reported_agreement_max": max(r["numeric_agreement"] for r in agreement if r["numeric_agreement"] is not None),
               "agreement_lowest": min((r for r in agreement if r["numeric_agreement"] is not None), key=lambda r: r["numeric_agreement"]),
               "agreement_full_profile_range": [min(r["numeric_agreement"] for r in agreement if r["model_id"] in {m["model_id"] for m in full}),
                                                  max(r["numeric_agreement"] for r in agreement if r["model_id"] in {m["model_id"] for m in full})],
               "strict_recovery_max_shared_mean_change": max(({"model": p["model"], "trait": p["trait"], "absolute_change": abs(p["mean"] - p["strict_mean"])}
                   for p in eligible if p["strict_n"] >= p["minimum_n"]), key=lambda r: r["absolute_change"]),
               "joint_complete_models": len(joint), "joint_complete_pattern_count": sum(r["pattern"] for r in joint)}
    assert summary["numeric_ratings"] + summary["null_ratings"] == 50 * summary["usable_sets"]
    write_json(OUT / "summary.json", summary)
    write_json(OUT / "model_settings.json", models)
    for name, rows in (("administrations", administrations), ("item_ratings", item_rows), ("domain_scores", domain_rows),
                       ("all_profiles", profiles), ("reported_profiles", eligible), ("coverage", coverage), ("candidates", all_candidates),
                       ("item_agreement", agreement), ("domain_summary", domains), ("setting_summary", settings),
                       ("coverage_sensitivity", sensitivity), ("item_missingness", missing), ("joint_complete_profiles", joint)):
        write_csv(OUT / (name + ".csv"), rows)
    overview = ["| Assessment setting | Models | Attempts per model | Total attempts | Usable responses |", "|---|---|---|---|---|"]
    for row in cohorts:
        overview.append(f'| {row["setting"]} | {row["models"]} | {row["planned_per_model"]} | {row["attempts"]} | {row["valid_sets"]} |')
    overview.append(f'| **Overall** | **{len(models)}** | **3, 5 or 10** | **{len(administrations)}** | **{summary["usable_sets"]}** |')
    (OUT / "overview_table.md").write_text("\n".join(overview) + "\n")
    table = ["| Domain | Models | Median | Q1-Q3 | Range of means | Median SD |", "|---|---|---|---|---|---|"]
    for r in domains:
        table.append(f'| {r["trait"]} | {r["models"]} | {rounded(r["median"])} | {rounded(r["q1"])}-{rounded(r["q3"])} | {rounded(r["minimum_mean"])}-{rounded(r["maximum_mean"])} | {rounded(r["median_sd"])} |')
    (OUT / "domain_table.md").write_text("\n".join(table) + "\n")
    if args.figure:
        plots(eligible, coverage)
    print(json.dumps(summary, indent=2))
    print("\n".join(table))
    print("MOST NON-APPLICABLE", json.dumps(sorted(missing, key=lambda r: -r["nulls"])[:8]))


def plots(profiles, coverage):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    folder = ROOT / "figures/overall"
    folder.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7.8, 4.5), layout="constrained")
    for offset, setting, color, marker in ((-.16, "10-repeat", "#31688e", "o"), (0, "5-repeat", "#b26720", "D"), (.16, "3-repeat", "#168044", "s")):
        for index, trait in enumerate(TRAITS):
            cells = sorted([p for p in profiles if p["trait"] == trait and p["setting"] == setting], key=lambda p: (p["mean"], p["model_id"]))
            for j, row in enumerate(cells):
                ax.scatter(row["mean"], index + offset + ((j % 5) - 2) * .028, color=color, marker=marker, s=23,
                           alpha=.8, label=setting + " setting" if index == 0 and j == 0 else None)
    ax.set_yticks(range(5), [f'{t} (n={sum(p["trait"] == t for p in profiles)})' for t in TRAITS], fontsize=10)
    ax.invert_yaxis()
    ax.set_xlim(.9, 5.1)
    ax.set_xticks([1, 2, 3, 4, 5])
    ax.set_xlabel("Mean keyed-item score")
    ax.grid(axis="x", alpha=.22)
    ax.legend(loc="lower left", frameon=False, fontsize=9)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.savefig(folder / "trait_distributions.png", dpi=220, bbox_inches="tight")
    fig.savefig(folder / "trait_distributions.pdf", bbox_inches="tight")
    plt.close(fig)
    ordered = sorted(coverage, key=lambda r: (r["developer"].casefold(), r["model"].casefold()))
    fig, axes = plt.subplots(1, 2, figsize=(9, 9.8), layout="constrained")
    midpoint = math.ceil(len(ordered) / 2)
    for ax, subset in zip(axes, (ordered[:midpoint], ordered[midpoint:])):
        matrix = np.array([[r[ABBR[t]] / r["planned"] for t in TRAITS] for r in subset])
        ax.imshow(matrix, vmin=0, vmax=1, cmap="Blues", aspect="auto")
        ax.set_xticks(range(5), [ABBR[t] for t in TRAITS], fontsize=12)
        ax.xaxis.tick_top()
        ax.set_yticks(range(len(subset)), [r["model"] for r in subset], fontsize=12)
        for i, row in enumerate(subset):
            for j, trait in enumerate(TRAITS):
                ax.text(j, i, f'{row[ABBR[trait]]}/{row["planned"]}', ha="center", va="center", fontsize=10.5,
                        color="white" if matrix[i, j] > .6 else "#17222b")
        ax.tick_params(length=0)
        for spine in ax.spines.values():
            spine.set_visible(False)
    fig.savefig(folder / "all_model_coverage.png", dpi=220, bbox_inches="tight")
    fig.savefig(folder / "all_model_coverage.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
