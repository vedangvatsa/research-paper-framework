#!/usr/bin/env python3
"""Additional descriptive analyses and publication tables, using saved data only."""

import csv
import itertools
import json
import statistics
from collections import Counter, defaultdict

from api_support import ROOT, write_json
from analyze_results import write_csv
from modern_io import build_payload
from reporting import rounded

OUT = ROOT / "results/overall"


def rows(name):
    with (OUT / name).open() as stream:
        return list(csv.DictReader(stream))


def common_agreement(maps, supports, labels):
    selected = [mid for mid, support in supports.items() if support]
    common = sorted(set.intersection(*(supports[mid] for mid in selected))) if selected else []
    result = []
    for mid in selected:
        values = []
        for item in common:
            counts = Counter(answer[item] for answer in maps[mid] if answer[item] is not None)
            n = sum(counts.values())
            values.append(sum(v * (v - 1) for v in counts.values()) / (n * (n - 1)))
        result.append({"model_id": mid, "model": labels[mid], "common_items": len(common),
                       "agreement": statistics.mean(values) if values else None})
    return common, result


def main():
    models = json.loads((OUT / "model_settings.json").read_text())
    summary = json.loads((OUT / "summary.json").read_text())
    prompt = json.loads((ROOT / "data/modern/frozen_manifest.json").read_text())["prompt"]
    configurations = []
    controls = Counter()
    for info in models:
        config = info["config"]
        payload = config["payload"] if "payload" in config else build_payload(config, prompt)
        generation = payload.get("generationConfig", {})
        cap = payload.get("max_tokens", payload.get("max_completion_tokens", payload.get("max_output_tokens", generation.get("maxOutputTokens"))))
        temperature = payload.get("temperature", generation.get("temperature", "Not requested"))
        reasoning = payload.get("reasoning", generation.get("thinkingConfig", {}))
        mode = payload.get("response_format", payload.get("text", {}).get("format", generation.get("responseMimeType", "Prompt only")))
        row = {key: info[key] for key in ("model_id", "model", "developer", "api_id", "setting", "planned", "minimum_n")}
        row.update({"temperature": temperature, "output_cap": cap, "reasoning": json.dumps(reasoning, sort_keys=True),
                    "json_control": json.dumps(mode, sort_keys=True), "generation_seed": payload.get("seed", "Not requested"),
                    "source_batch": info["batch"], "service": config["service"]})
        configurations.append(row)
        controls[(info["setting"], str(temperature), cap)] += 1
    write_csv(OUT / "model_configurations.csv", configurations)
    profiles = rows("all_profiles.csv")
    write_csv(OUT / "unreported_traits.csv", [row for row in profiles if row["eligible"] != "True"])
    write_csv(OUT / "excluded_models.csv", [row for row in rows("candidates.csv") if row["main_tested"] != "True"])
    score_table = ["| Model | Domain | Mean | Sample SD | Observed range | Complete/planned |", "|---|---|---|---|---|---|"]
    for row in profiles:
        if row["eligible"] == "True":
            score_table.append(f'| {row["model"]} | {row["trait"]} | {rounded(row["mean"])} | {rounded(row["sd"])} | {rounded(row["minimum"])}-{rounded(row["maximum"])} | {row["n"]}/{row["planned"]} |')
    (OUT / "trait_score_table.md").write_text("\n".join(score_table) + "\n")
    by_unit = defaultdict(dict)
    unit_models = {}
    for row in rows("item_ratings.csv"):
        if row["status"] == "valid":
            by_unit[row["unit"]][int(row["item"])] = int(row["raw"]) if row["raw"] else None
            unit_models[row["unit"]] = row["model_id"]
    maps = defaultdict(list)
    for unit, answer in by_unit.items():
        maps[unit_models[unit]].append(answer)
    supports = {mid: {item for item in range(1, 51) if sum(answer[item] is not None for answer in answers) >= 2} for mid, answers in maps.items()}
    labels = {row["model_id"]: row["model"] for row in models}
    common, agreement = common_agreement(maps, supports, labels)
    write_csv(OUT / "common_item_agreement.csv", agreement)
    own = {row["model_id"]: float(row["numeric_agreement"]) for row in rows("item_agreement.csv") if row["numeric_agreement"]}
    reversals = []
    for a, b in itertools.combinations(agreement, 2):
        if a["agreement"] is not None and (own[a["model_id"]] - own[b["model_id"]]) * (a["agreement"] - b["agreement"]) < -1e-12:
            reversals.append({"a": a["model_id"], "b": b["model_id"]})
    items = json.loads((ROOT / "data/instrument.json").read_text())
    full_ids = set(summary["complete_profile_ids"])
    # Whole-questionnaire numeric maps keep both item orientation and occasion fixed.
    polarity = []
    for mid in sorted(full_ids):
        answers = [answer for answer in maps[mid] if all(v is not None for v in answer.values())]
        for trait in dict.fromkeys(item["trait"] for item in items):
            for positive in (True, False):
                selected = [item["id"] for item in items if item["trait"] == trait and item["positive"] == positive]
                values = [answer[i] if positive else 6 - answer[i] for answer in answers for i in selected]
                polarity.append({"model_id": mid, "model": labels[mid], "trait": trait, "positive": positive,
                                 "assessments": len(answers), "items": len(selected), "keyed_mean": statistics.mean(values)})
    write_csv(OUT / "keying_diagnostics.csv", polarity)
    details = {"controls": [{"setting": s, "temperature": t, "output_cap": cap, "models": n} for (s, t, cap), n in controls.items()],
               "common_item_ids": common, "common_models": len(agreement),
               "common_domain_counts": dict(Counter(item["trait"] for item in items if item["id"] in common)),
               "common_agreement_range": [min(r["agreement"] for r in agreement), max(r["agreement"] for r in agreement)] if common else None,
               "strict_pairwise_reversals": reversals,
               "full_profile_item_support": sorted(set.intersection(*(supports[mid] for mid in full_ids))),
               "coverage_threshold_totals": {str(f): sum(int(r["models"]) for r in rows("coverage_sensitivity.csv") if float(r["required_fraction"]) == f) for f in (.4, .5, .6, .8, 1)},
               "scope": "Retrospective descriptions; common support and complete profiles select configurations/items rather than validating latent traits."}
    write_json(OUT / "details.json", details)
    print(json.dumps({**details, "strict_pairwise_reversals": len(reversals)}, indent=2))


if __name__ == "__main__":
    main()
