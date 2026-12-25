#!/usr/bin/env python3
"""Reproduce descriptive tables/figure from frozen main-study records, without inference."""

import argparse
import csv
import hashlib
import json
import statistics
from collections import Counter

from api_support import ROOT, credentials, now, request, write_json
from collect import DATA, attempt_records, budget_total, extract, load
from prepare_study import digest
from scoring import TRAITS, score, validate


def summarize(values):
    values = [v for v in values if v is not None]
    return {"n": len(values), "mean": statistics.mean(values) if values else None,
            "sd": statistics.stdev(values) if len(values) > 1 else None}


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def diagnostics():
    rows = []
    for attempt in attempt_records():
        if not attempt.get("completed_at"):
            rows.append({"unit": attempt["unit"], "status": "interrupted"})
        elif attempt["response"]["status"] != 200 or attempt["response"]["data"].get("error"):
            body = attempt["response"]["data"]
            error = body.get("error", body)
            rows.append({"unit": attempt["unit"], "status": attempt["response"]["status"],
                         "message": error.get("message", str(error)) if isinstance(error, dict) else str(error)})
    print(json.dumps(rows, indent=2))


def figure(profiles, models):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    matrix = np.array([[next(p["mean"] for p in profiles if p["model_id"] == m["id"] and p["trait"] == t)
                        for t in TRAITS] for m in models], dtype=float)
    cmap = plt.get_cmap("viridis").copy()
    cmap.set_bad("#e8e8e8")
    fig, ax = plt.subplots(figsize=(8.7, 9.2), layout="constrained")
    image = ax.imshow(np.ma.masked_invalid(matrix), cmap=cmap, vmin=1, vmax=5, aspect="auto")
    ax.set_xticks(range(5), ["Extraversion", "Agreeableness", "Conscientiousness", "Emotional\nStability", "Intellect/\nImagination"], fontsize=9)
    ax.set_yticks(range(len(models)), [m["label"] for m in models], fontsize=9)
    ax.tick_params(length=0, pad=7)
    for row, model in enumerate(models):
        for col, trait in enumerate(TRAITS):
            value = next(p for p in profiles if p["model_id"] == model["id"] and p["trait"] == trait)
            text = "NA" if value["n"] == 0 else f'{value["mean"]:.2f}  ({value["n"]})'
            color = "#555555" if value["n"] == 0 else ("white" if value["mean"] < 3.5 else "#202020")
            ax.text(col, row, text, ha="center", va="center", fontsize=8.5, color=color)
    bar = fig.colorbar(image, ax=ax, orientation="horizontal", shrink=.6, pad=.025, ticks=[1, 2, 3, 4, 5])
    bar.set_label("Domain mean on the published 1-5 scale", fontsize=9)
    for spine in ax.spines.values():
        spine.set_visible(False)
    (ROOT / "figures").mkdir(exist_ok=True)
    fig.savefig(ROOT / "figures/personality_profiles.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--diagnostics", action="store_true")
    parser.add_argument("--reconcile", action="store_true", help="Read current OpenRouter usage, no inference")
    parser.add_argument("--figure", action="store_true")
    args = parser.parse_args()
    if args.diagnostics:
        diagnostics()
        return
    config = load(DATA / "frozen_manifest.json")
    items = load(DATA / "instrument.json")
    assert digest(items) == config["instrument_sha256"]
    models = {m["id"]: m for m in config["models"]}
    attempts = {a["id"]: a for a in attempt_records()}
    runs = {r["unit"]: r for p in (DATA / "runs").glob("main-*.json") for r in [load(p)]}
    assert set(runs) == {r["unit"] for r in config["schedule"]}, "Main collection is incomplete"
    administrations, scores, item_rows = [], [], []
    for entry in config["schedule"]:
        record, model = runs[entry["unit"]], models[entry["model_id"]]
        assert record["stage"] == "main"
        assert record["request_sha256"] == digest(model["payload"])
        assert 1 <= len(record["attempt_ids"]) <= 2
        attempt = attempts[record["terminal_attempt_id"]]
        assert attempt["request"] == model["payload"]
        assert attempt["started_at"] > config["frozen_at"]
        response = attempt.get("response", {})
        if response.get("status") == 200 and not response["data"].get("error"):
            text, finish, _, _ = extract(response, model["service"])
            parsed = validate(text, finish)
            assert parsed == record["validation"]
        else:
            parsed = record["validation"]
            assert parsed["ratings"] is None
        ratings = parsed["ratings"]
        domains = score(ratings, items)
        administrations.append({"unit": entry["unit"], "model_id": model["id"], "model": model["label"],
                                "repetition": entry["repetition"], "status": parsed["status"],
                                "null_items": parsed.get("null_items"),
                                "scorable_domains": sum(v["mean"] is not None for v in domains.values()),
                                "started_at": attempt["started_at"], "completed_at": attempt.get("completed_at")})
        for trait, result in domains.items():
            scores.append({"unit": entry["unit"], "model_id": model["id"], "trait": trait,
                           "mean": result["mean"], "numeric_items": result["numeric_items"]})
        for item in items:
            item_rows.append({"unit": entry["unit"], "model_id": model["id"], "item": item["id"],
                              "rating": ratings.get(str(item["id"])) if ratings else None,
                              "administration_status": parsed["status"]})
    profiles = []
    for model in models.values():
        for trait in TRAITS:
            cells = [s["mean"] for s in scores if s["model_id"] == model["id"] and s["trait"] == trait]
            profiles.append({"model_id": model["id"], "model": model["label"], "trait": trait, **summarize(cells)})
    by_model = []
    for model in models.values():
        rows = [a for a in administrations if a["model_id"] == model["id"]]
        by_model.append({"model_id": model["id"], "model": model["label"], "service": model["service"],
                         "api_id": model["model"], "provider_tag": model["provider_tag"],
                         "statuses": dict(Counter(a["status"] for a in rows)),
                         "null_items": sum(a["null_items"] or 0 for a in rows),
                         "complete_five_domain_administrations": sum(a["scorable_domains"] == 5 for a in rows)})
    costs = []
    for service in ("openrouter", "groq", "cohere"):
        for stage in ("setup", "main"):
            records = [a for a in attempts.values() if a["service"] == service and a["stage"] == stage]
            costs.append({"service": service, "stage": stage, "http_attempts": len(records),
                          "reported_cost_usd": sum(a.get("reported_cost_usd") or 0 for a in records),
                          "catalog_estimated_cost_usd": sum(a.get("catalog_estimated_cost_usd") or 0 for a in records),
                          "unknown_cost_attempts": sum(a.get("reported_cost_usd") is None and a.get("catalog_estimated_cost_usd") is None for a in records),
                          "budget_accounted_usd": budget_total(records),
                          "input_tokens": sum(a.get("input_tokens") or 0 for a in records),
                          "output_tokens": sum(a.get("output_tokens") or 0 for a in records)})
    summary = {"analyzed_at": now(), "models": len(models), "developers": len({m["developer"] for m in models.values()}),
               "main_administrations": len(administrations), "scheduled_item_positions": len(item_rows),
               "statuses": dict(Counter(a["status"] for a in administrations)),
               "numeric_ratings": sum(r["rating"] is not None for r in item_rows),
               "explicit_nulls": sum(a["null_items"] or 0 for a in administrations),
               "scorable_domain_administrations": sum(s["mean"] is not None for s in scores),
               "available_profile_cells": sum(p["n"] > 0 for p in profiles),
               "cells_with_ten_administrations": sum(p["n"] == 10 for p in profiles),
               "complete_five_domain_administrations": sum(a["scorable_domains"] == 5 for a in administrations),
               "collection_start": min(a["started_at"] for a in administrations),
               "collection_end": max(a["completed_at"] for a in administrations if a["completed_at"]),
               "profiles": profiles, "models_detail": by_model, "costs": costs,
               "budget_accounted_total_usd": budget_total(list(attempts.values()))}
    assert summary["numeric_ratings"] + summary["explicit_nulls"] == 50 * summary["statuses"].get("valid", 0)
    assert summary["budget_accounted_total_usd"] <= config["operating_cap_usd"]
    if args.reconcile:
        result = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
        assert result["status"] == 200
        current = result["data"]["data"]
        reconciliation = {"checked_at": now(), "initial_usage_usd": config["openrouter_initial_usage_usd"],
                          "final_usage_usd": current["usage"], "remaining_key_allowance_usd": current["limit_remaining"],
                          "account_usage_delta_usd": current["usage"] - config["openrouter_initial_usage_usd"],
                          "sum_response_costs_usd": sum(c["reported_cost_usd"] for c in costs if c["service"] == "openrouter")}
        previous = DATA / "billing_reconciliation.json"
        if previous.exists():
            old = load(previous)
            write_json(DATA / "billing_history" / (old["checked_at"].replace(":", "-") + ".json"), old)
        write_json(DATA / "billing_reconciliation.json", reconciliation)
    if (DATA / "billing_reconciliation.json").exists():
        summary["openrouter_reconciliation"] = load(DATA / "billing_reconciliation.json")
    out = ROOT / "archive/v1/results" if (ROOT / "archive/v1/results").exists() else ROOT / "results"
    write_json(out / "summary.json", summary)
    write_csv(out / "administrations.csv", administrations)
    write_csv(out / "domain_scores.csv", scores)
    write_csv(out / "item_ratings.csv", item_rows)
    write_csv(out / "model_profiles.csv", profiles)
    write_csv(out / "costs.csv", costs)
    write_csv(out / "model_configurations.csv", [
        {k: m[k] for k in ("id", "label", "developer", "service", "model", "provider", "provider_tag", "request_sha256")}
        for m in models.values()])
    lines = ["| Model | E | A | C | ES | I |", "|---|---|---|---|---|---|"]
    for model in models.values():
        cells = []
        for trait in TRAITS:
            p = next(p for p in profiles if p["model_id"] == model["id"] and p["trait"] == trait)
            sd = "NA" if p["sd"] is None else f'{p["sd"]:.2f}'
            cells.append("NA" if not p["n"] else f'{p["mean"]:.2f} ({sd}; {p["n"]})')
        lines.append("| " + model["label"] + " | " + " | ".join(cells) + " |")
    (out / "profile_table.md").write_text("\n".join(lines) + "\n")
    if args.figure:
        figure(profiles, list(models.values()))
    # Inspect actual retained artifacts without ever displaying credential values.
    secrets = list(credentials().values())
    for path in ROOT.rglob("*"):
        if path.is_file() and path.name != ".env":
            contents = path.read_bytes()
            assert not any(secret.encode() in contents for secret in secrets if secret), "Credential in artifact: " + str(path)
    print(json.dumps({k: v for k, v in summary.items() if k not in ("profiles", "models_detail")}, indent=2))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
