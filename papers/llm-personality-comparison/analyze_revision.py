#!/usr/bin/env python3
"""Combine the two cohorts, recover explicit formats, and publish a coverage-qualified panel."""

import argparse
import hashlib
import json
import shutil
from collections import Counter

from api_support import ROOT, credentials, now, request, write_json
from analyze_results import summarize, write_csv
from collect import budget_total, extract, load
from validated_recovery import recover
from scoring import TRAITS, score, validate

OUT = ROOT / "results/revision_v2"


def make_figure(profiles, models):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    values = {(p["model_id"], p["trait"]): p for p in profiles}
    matrix = np.array([[values[(m["id"], t)]["mean"] for t in TRAITS] for m in models])
    assert np.isfinite(matrix).all()
    fig, ax = plt.subplots(figsize=(7.2, max(6, .33 * len(models) + 2)), layout="constrained")
    image = ax.imshow(matrix, vmin=1, vmax=5, cmap="viridis", aspect="auto")
    ax.set_xticks(range(5), ["Extraversion", "Agreeableness", "Conscientiousness", "Emotional Stability", "Intellect/Imagination"], fontsize=9, rotation=35, ha="right")
    ax.set_yticks(range(len(models)), [m["label"] for m in models], fontsize=9.5)
    ax.tick_params(length=0, pad=6)
    for row, model in enumerate(models):
        for column, trait in enumerate(TRAITS):
            cell = values[(model["id"], trait)]
            ax.text(column, row, f'{cell["mean"]:.2f} ({cell["n"]})', ha="center", va="center", fontsize=10,
                    color="white" if cell["mean"] < 3.5 else "#202020")
    for spine in ax.spines.values():
        spine.set_visible(False)
    bar = fig.colorbar(image, ax=ax, orientation="horizontal", shrink=.65, pad=.035, ticks=[1, 2, 3, 4, 5])
    bar.set_label("Domain mean on the published 1-5 scale", fontsize=9)
    destination = ROOT / "figures/revision_v2"
    destination.mkdir(parents=True, exist_ok=True)
    fig.savefig(destination / "complete_profiles.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--figure", action="store_true")
    parser.add_argument("--reconcile", action="store_true")
    parser.add_argument("--publish", action="store_true", help="Archive original outputs and update current result aliases")
    args = parser.parse_args()
    if args.publish and (ROOT / "data/modern/frozen_manifest.json").exists():
        parser.error("The current publication is the modern cohort. Use publish_modern.py; recompute historical data without --publish.")
    items = load(ROOT / "data/instrument.json")
    extension = load(ROOT / "data/revision_v2/frozen_manifest.json")
    threshold = extension["minimum_domain_n"]
    models, administrations, domain_rows, item_rows, all_attempts = [], [], [], [], []
    strict_cells = {}
    for cohort, directory in (("original", ROOT / "data"), ("extension", ROOT / "data/revision_v2")):
        config = load(directory / "frozen_manifest.json")
        for filename, expected in config["file_sha256"].items():
            target = directory / "protocol_at_freeze.md" if filename in ("research_protocol.md", "revision_protocol.md") else ROOT / filename
            assert hashlib.sha256(target.read_bytes()).hexdigest() == expected
        cohort_models = {m["id"]: {**m, "cohort": cohort} for m in config["models"]}
        models.extend(cohort_models.values())
        attempts = {a["id"]: a for path in (directory / "attempts").glob("*.json") for a in [load(path)]}
        all_attempts.extend(attempts.values())
        actual_units = {path.stem for path in (directory / "runs").glob("main-*.json")}
        assert actual_units == {entry["unit"] for entry in config["schedule"]}
        for entry in config["schedule"]:
            run = load(directory / "runs" / (entry["unit"] + ".json"))
            model = cohort_models[entry["model_id"]]
            attempt = attempts[run["terminal_attempt_id"]]
            assert attempt["request"] == model["payload"]
            assert attempt["started_at"] > config["frozen_at"]
            response = attempt.get("response", {})
            if response.get("status") == 200 and not response["data"].get("error"):
                text, finish, _, _ = extract(response, model["service"])
                parsed, strict = recover(text, finish), validate(text, finish)
                if strict["status"] == "valid":
                    assert parsed["ratings"] == strict["ratings"], "Recovery changed a previously valid answer"
            else:
                parsed = {"status": run["validation"]["status"], "ratings": None, "recovered": False}
                strict = {"status": parsed["status"], "ratings": None}
            domains, strict_domains = score(parsed["ratings"], items), score(strict["ratings"], items)
            administrations.append({"unit": entry["unit"], "cohort": cohort, "model_id": model["id"],
                                    "model": model["label"], "repetition": entry["repetition"],
                                    "strict_status": strict["status"], "status": parsed["status"],
                                    "format_recovered": parsed["recovered"],
                                    "normalizations": ";".join(parsed.get("normalizations", [])),
                                    "null_items": parsed.get("null_items"),
                                    "complete_domains": sum(v["mean"] is not None for v in domains.values()),
                                    "started_at": attempt["started_at"], "completed_at": attempt.get("completed_at")})
            for trait, result in domains.items():
                domain_rows.append({"unit": entry["unit"], "cohort": cohort, "model_id": model["id"],
                                    "trait": trait, "mean": result["mean"], "numeric_items": result["numeric_items"]})
                strict_cells.setdefault((model["id"], trait), []).append(strict_domains[trait]["mean"])
            for item in items:
                item_rows.append({"unit": entry["unit"], "cohort": cohort, "model_id": model["id"], "item": item["id"],
                                  "rating": parsed["ratings"].get(str(item["id"])) if parsed["ratings"] else None,
                                  "administration_status": parsed["status"]})
    profiles, coverage = [], []
    for model in models:
        cells = []
        for trait in TRAITS:
            values = [row["mean"] for row in domain_rows if row["model_id"] == model["id"] and row["trait"] == trait]
            profile = {"model_id": model["id"], "model": model["label"], "cohort": model["cohort"], "trait": trait, **summarize(values)}
            profiles.append(profile)
            cells.append(profile)
        records = [a for a in administrations if a["model_id"] == model["id"]]
        minimum = min(cell["n"] for cell in cells)
        coverage.append({"model_id": model["id"], "model": model["label"], "developer": model["developer"],
                         "cohort": model["cohort"], "api_id": model["model"], "service": model["service"],
                         "provider_tag": model["provider_tag"], "main_attempts": len(records),
                         "valid_responses": sum(a["status"] == "valid" for a in records),
                         "format_recovered": sum(a["format_recovered"] for a in records),
                         **{trait: cell["n"] for trait, cell in zip(TRAITS, cells)}, "minimum_domain_n": minimum,
                         "included": minimum >= threshold,
                         "reason": "All five domains have at least five scores" if minimum >= threshold else "Fewer than five complete administrations in at least one domain"})
    candidates = load(ROOT / "data/revision_v2/candidates.json")["models"]
    for model in candidates:
        if model["id"] not in {m["id"] for m in models}:
            coverage.append({"model_id": model["id"], "model": model["label"], "developer": model["developer"],
                             "cohort": "extension_setup_only", "api_id": model["model"], "service": model["service"],
                             "provider_tag": model["provider_tag"], "main_attempts": 0, "valid_responses": 0,
                             "format_recovered": 0, **{trait: 0 for trait in TRAITS}, "minimum_domain_n": 0,
                             "included": False, "reason": "Final setup request exhausted transport retry; no main data"})
    coverage.sort(key=lambda r: r["model_id"])
    included_ids = {row["model_id"] for row in coverage if row["included"]}
    selected = [model for model in models if model["id"] in included_ids]
    selected.sort(key=lambda m: (m["developer"].lower(), m["label"].lower()))
    selected_profiles = [p for m in selected for p in profiles if p["model_id"] == m["id"]]
    assert all(p["n"] >= threshold and p["mean"] is not None and p["sd"] is not None for p in selected_profiles)
    strict_eligible = [m["id"] for m in models if all(summarize(strict_cells[(m["id"], t)])["n"] >= threshold for t in TRAITS)]
    trait_ranges = {}
    for trait in TRAITS:
        cells = [p for p in selected_profiles if p["trait"] == trait]
        low, high = min(cells, key=lambda p: p["mean"]), max(cells, key=lambda p: p["mean"])
        trait_ranges[trait] = {"minimum_model": low["model"], "minimum_mean": low["mean"],
                               "maximum_model": high["model"], "maximum_mean": high["mean"],
                               "range": high["mean"] - low["mean"]}
    costs = []
    for service in ("openrouter", "groq", "cohere"):
        group = [a for a in all_attempts if a["service"] == service]
        costs.append({"service": service, "attempts": len(group),
                      "reported_usd": sum(a.get("reported_cost_usd") or 0 for a in group),
                      "catalog_estimated_usd": sum(a.get("catalog_estimated_cost_usd") or 0 for a in group),
                      "conservative_ledger_usd": budget_total(group)})
    summary = {"analyzed_at": now(), "screened_candidates": len(coverage), "models_with_main_data": len(models),
               "tested_developers": len({m["developer"] for m in models}),
               "included_models": len(selected), "included_developers": len({m["developer"] for m in selected}),
               "included_ids": [m["id"] for m in selected], "minimum_domain_n": threshold,
               "excluded_candidates": len(coverage) - len(selected), "main_administrations": len(administrations),
               "setup_administrations": sum(1 for directory in (ROOT / "data", ROOT / "data/revision_v2") for _ in (directory / "runs").glob("setup-*.json")),
               "http_attempts": len(all_attempts), "statuses": dict(Counter(a["status"] for a in administrations)),
               "strict_valid_responses": sum(a["strict_status"] == "valid" for a in administrations),
               "format_recovered_responses": sum(a["format_recovered"] for a in administrations),
               "numeric_ratings": sum(row["rating"] is not None for row in item_rows),
               "explicit_nulls": sum(a["null_items"] or 0 for a in administrations),
               "all_domain_administration_scores": sum(row["mean"] is not None for row in domain_rows),
               "comparison_domain_administration_scores": sum(p["n"] for p in selected_profiles),
               "comparison_cells": len(selected_profiles),
               "comparison_cells_with_ten": sum(p["n"] == 10 for p in selected_profiles),
               "strict_parser_eligible_models": len(strict_eligible), "strict_parser_eligible_ids": strict_eligible,
               "trait_ranges_in_comparison": trait_ranges,
               "coverage_threshold_sensitivity": {str(n): sum(row["minimum_domain_n"] >= n for row in coverage) for n in (2, 5, 8, 10)},
               "collection_windows": {c: {"start": min(a["started_at"] for a in administrations if a["cohort"] == c),
                                           "end": max(a["completed_at"] for a in administrations if a["cohort"] == c and a["completed_at"])}
                                      for c in ("original", "extension")},
               "costs": costs, "cumulative_ledger_usd": budget_total(all_attempts)}
    assert summary["numeric_ratings"] + summary["explicit_nulls"] == 50 * summary["statuses"]["valid"]
    assert summary["cumulative_ledger_usd"] <= .48
    if args.reconcile:
        response = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
        assert response["status"] == 200
        key = response["data"]["data"]
        current = {"checked_at": now(), "usage_usd": key["usage"], "remaining_key_allowance_usd": key["limit_remaining"],
                   "captured_response_costs_usd": costs[0]["reported_usd"],
                   "unallocated_difference_usd": key["usage"] - costs[0]["reported_usd"]}
        path = OUT / "account_reconciliation.json"
        if path.exists():
            old = load(path)
            write_json(OUT / "billing_history" / (old["checked_at"].replace(":", "-") + ".json"), old)
        write_json(path, current)
    if (OUT / "account_reconciliation.json").exists():
        summary["account_reconciliation"] = load(OUT / "account_reconciliation.json")
    write_json(OUT / "summary.json", summary)
    for name, rows in (("administrations", administrations), ("domain_scores", domain_rows), ("item_ratings", item_rows),
                       ("all_profiles", profiles), ("comparison_profiles", selected_profiles), ("coverage", coverage),
                       ("excluded_models", [row for row in coverage if not row["included"]]), ("costs", costs)):
        write_csv(OUT / (name + ".csv"), rows)
    lines = ["| Model | E | A | C | ES | I |", "|---|---|---|---|---|---|"]
    for model in selected:
        cells = [next(p for p in profiles if p["model_id"] == model["id"] and p["trait"] == t) for t in TRAITS]
        lines.append("| " + model["label"] + " | " + " | ".join(f'{p["mean"]:.2f} ({p["sd"]:.2f}; {p["n"]})' for p in cells) + " |")
    table = "\n".join(lines) + "\n"
    assert "NA" not in table
    (OUT / "comparison_table.md").write_text(table)
    if args.figure:
        make_figure(selected_profiles, selected)
    if args.publish:
        archive = ROOT / "archive/v1/results"
        if not archive.exists():
            archive.mkdir(parents=True)
            for path in (ROOT / "results").iterdir():
                if path.is_file():
                    shutil.copy2(path, archive / path.name)
        aliases = {"comparison_profiles.csv": "model_profiles.csv", "comparison_table.md": "profile_table.md",
                   "summary.json": "summary.json", "coverage.csv": "model_configurations.csv",
                   "administrations.csv": "administrations.csv", "domain_scores.csv": "domain_scores.csv",
                   "item_ratings.csv": "item_ratings.csv", "costs.csv": "costs.csv",
                   "excluded_models.csv": "excluded_models.csv"}
        for source, destination in aliases.items():
            shutil.copy2(OUT / source, ROOT / "results" / destination)
    for path in ROOT.rglob("*"):
        if path.is_file() and path.name != ".env":
            contents = path.read_bytes()
            assert not any(secret.encode() in contents for secret in credentials().values() if secret), "Credential found in artifact"
    print(json.dumps(summary, indent=2))
    print(table)
    print("Excluded from main panel:")
    for row in coverage:
        if not row["included"]:
            print(row["model"], [row[t] for t in TRAITS], row["reason"])


if __name__ == "__main__":
    main()
