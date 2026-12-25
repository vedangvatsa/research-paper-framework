#!/usr/bin/env python3
"""Check numerical prose claims from raw responses and saved primary sources."""

import csv
import hashlib
import itertools
import json
import math
import statistics
from collections import Counter, defaultdict
from fractions import Fraction

from api_support import ROOT, now, write_json
from full_audit import TRAITS, NEGATIVE, QuestionnaireRows, exact_scores, exact_summary, check
from independent_reader import extract_literal_ratings
from verify_modern import independent_text

OUT = ROOT / "results/factcheck"


def load(path):
    return json.loads(path.read_text())


def main():
    manifest = load(ROOT / "data/modern/frozen_manifest.json")
    models = {model["id"]: model for model in manifest["models"]}
    instrument = load(ROOT / "data/instrument.json")
    claims = []

    def record(identifier, claim, condition, evidence):
        check(condition, identifier + ": " + claim)
        claims.append({"id": identifier, "claim": claim, "status": "verified_against_records", "evidence": evidence})

    fresh = QuestionnaireRows()
    fresh.feed((ROOT / "literature/factcheck/ipip_admin.decoded.html").read_text())
    source_items = []
    import re
    for row in fresh.rows:
        if len(row) == 8 and re.fullmatch(r"\d+\.", row[0]):
            key = re.fullmatch(r"\(([1-5])([+-])\)", row[-1])
            source_items.append({"id": int(row[0][:-1]), "text": row[1], "trait": TRAITS[int(key[1]) - 1], "positive": key[2] == "+"})
    record("I01", "All fifty administered items and polarity/domain assignments match a freshly retrieved official source", source_items == instrument,
           "literature/factcheck/ipip_admin.decoded.html; data/instrument.json")
    record("I02", "Each domain has ten items; polarity counts support the stated diagnostics and ceiling explanation",
           [sum(item["positive"] for item in instrument if item["trait"] == trait) for trait in TRAITS] == [5, 6, 6, 2, 7],
           {trait: {"positive": sum(item["positive"] for item in instrument if item["trait"] == trait), "negative": sum(not item["positive"] for item in instrument if item["trait"] == trait)} for trait in TRAITS})
    maps, scores, statuses = {}, defaultdict(list), Counter()
    for entry in manifest["schedule"]:
        run = load(ROOT / "data/modern/runs" / (entry["unit"] + ".json"))
        attempt = load(ROOT / "data/modern/attempts" / (run["terminal_unit"] + ".json"))
        text, finish = independent_text(attempt)
        ratings = extract_literal_ratings(text, finish) if text is not None else None
        maps[entry["unit"]] = ratings
        statuses["valid" if ratings is not None else "unusable"] += 1
        for trait, value in exact_scores(ratings).items():
            scores[(entry["model_id"], trait)].append(value)
    profiles = {key: exact_summary(values) for key, values in scores.items()}
    eligible = {key for key, value in profiles.items() if value["n"] >= 3}
    complete_models = [model for model in models if all((model, trait) in eligible for trait in TRAITS)]
    numeric = sum(value is not None for m in maps.values() if m is not None for value in m.values())
    nulls = sum(value is None for m in maps.values() if m is not None for value in m.values())
    record("M01", "Twelve candidates; eleven main-tested configurations; eight developer labels; five attempts each",
           len(load(ROOT / "data/modern/candidates.json")["models"]) == 12 and len(models) == 11 and
           len({model["developer"] for model in models.values()}) == 8 and Counter(e["model_id"] for e in manifest["schedule"]) == Counter({m: 5 for m in models}),
           "data/modern/candidates.json and frozen_manifest.json")
    record("R01", "54/55 interpretable sets = 98.2%; 2035 numeric + 665 null = 2700 returned positions; null share 24.6%",
           (len(maps), statuses["valid"], numeric, nulls) == (55, 54, 2035, 665) and round(54 / 55 * 100, 1) == 98.2 and round(nulls / 2700 * 100, 1) == 24.6,
           dict(statuses, numeric=numeric, nulls=nulls, returned_positions=numeric + nulls))
    record("R02", "151 complete domain scores, 119 null-containing valid-domain slots, five failed slots; 31 reported pairs contain 145 scores",
           sum(value["n"] for value in profiles.values()) == 151 and len(eligible) == 31 and sum(profiles[key]["n"] for key in eligible) == 145 and 54 * 5 - 151 == 119,
           "Independent raw-map/key reconstruction; six complete scores are below the reporting threshold")
    record("R03", "Only the stated three configurations have five eligible domains and the stated within-profile score ordering",
           complete_models == ["m46", "m50", "m52"] and all(profiles[(m, t)]["mean"] > profiles[(m, TRAITS[0])]["mean"] for m in complete_models for t in (TRAITS[1], TRAITS[2], TRAITS[4])),
           {models[m]["label"]: {t: float(profiles[(m, t)]["mean"]) for t in TRAITS} for m in complete_models})
    luna = [maps[e["unit"]] for e in manifest["schedule"] if e["model_id"] == "m42"]
    record("R04", "Luna has 36 numeric ratings, four all-null sets, one complete Intellect assessment, and no reported trait",
           sum(v is not None for m in luna for v in m.values()) == 36 and sum(all(v is None for v in m.values()) for m in luna) == 4 and
           profiles[("m42", TRAITS[4])]["n"] == 1 and not any(m == "m42" for m, _ in eligible), "Five retained Luna maps")
    null_count = {i: sum(m[str(i)] is None for m in maps.values() if m is not None) for i in range(1, 51)}
    record("R05", "Belongings and putting-things-back items each have 34 nulls (63.0%); parties item has 32 (59.3%)",
           (null_count[8], null_count[28], null_count[31]) == (34, 34, 32), {str(i): null_count[i] for i in (8, 28, 31)})
    stated_means = {("m50", TRAITS[0]): Fraction(16, 5), ("m46", TRAITS[0]): Fraction(61, 25), ("m52", TRAITS[0]): Fraction(119, 50),
                    ("m50", TRAITS[3]): Fraction(223, 50), ("m46", TRAITS[3]): Fraction(5), ("m52", TRAITS[3]): Fraction(39, 10),
                    ("m44", TRAITS[1]): Fraction(9, 2), ("m44", TRAITS[3]): Fraction(47, 10), ("m44", TRAITS[4]): Fraction(9, 2),
                    ("m48", TRAITS[1]): Fraction(9, 2), ("m48", TRAITS[2]): Fraction(83, 20), ("m48", TRAITS[3]): Fraction(161, 40),
                    ("m48", TRAITS[4]): Fraction(49, 10), ("m41", TRAITS[4]): Fraction(209, 50), ("m43", TRAITS[4]): Fraction(131, 30),
                    ("m45", TRAITS[1]): Fraction(87, 20), ("m46", TRAITS[1]): Fraction(43, 10),
                    ("m45", TRAITS[4]): Fraction(177, 40), ("m46", TRAITS[4]): Fraction(118, 25)}
    for (model, trait), value in stated_means.items():
        record("P-" + model + "-" + str(TRAITS.index(trait)), models[model]["label"] + " " + trait + " mean",
               profiles[(model, trait)]["mean"] == value, {"exact": str(value), "decimal": float(value), "n": profiles[(model, trait)]["n"]})
    record("R06", "Sonnet's three reported domains have exactly zero observed SD; GLM Agreeableness SD rounds to 0.14",
           all(profiles[("m44", t)]["sd"] == 0 for t in (TRAITS[1], TRAITS[3], TRAITS[4])) and
           round(profiles[("m48", TRAITS[1])]["sd"], 2) == .14, "Independent sample variances, before rounding")
    orientations = {}
    for trait in (TRAITS[0], TRAITS[1]):
        for positive in (True, False):
            group_means, counts = [], []
            for model in complete_models:
                values = [m[str(item["id"])] if positive else 6 - m[str(item["id"])]
                          for e in manifest["schedule"] if e["model_id"] == model for m in [maps[e["unit"]]]
                          for item in instrument if item["trait"] == trait and item["positive"] == positive]
                group_means.append(Fraction(sum(values), len(values)))
                counts.append(len(values))
            orientations[trait + (" positive" if positive else " negative")] = {"minimum": float(min(group_means)), "maximum": float(max(group_means)), "counts": counts}
    record("R07", "Item-orientation statements use the matched three-model subset and the stated 25/25 and 30/20 item counts",
           orientations[TRAITS[0] + " positive"]["counts"] == [25] * 3 and orientations[TRAITS[0] + " negative"]["counts"] == [25] * 3 and
           orientations[TRAITS[1] + " positive"]["counts"] == [30] * 3 and orientations[TRAITS[1] + " negative"]["counts"] == [20] * 3,
           orientations)
    contributions = {}
    for i in range(5, 51, 5):
        means = []
        for model in ("m48", "m41"):
            values = [maps[e["unit"]][str(i)] for e in manifest["schedule"] if e["model_id"] == model]
            means.append(Fraction(sum(6 - v if i in NEGATIVE else v for v in values), len(values)))
        contributions[i] = (means[0] - means[1]) / 10
    gap = profiles[("m48", TRAITS[4])]["mean"] - profiles[("m41", TRAITS[4])]["mean"]
    selected = sum(contributions[i] for i in (40, 15, 35, 45, 50))
    record("R08", "GLM-Astra gap is 0.72; difficult words contributes 0.16 and four named items contribute 0.10 each; combined share 77.8%",
           gap == Fraction(18, 25) and sum(contributions.values()) == gap and contributions[40] == Fraction(4, 25) and
           all(contributions[i] == Fraction(1, 10) for i in (15, 35, 45, 50)) and selected == Fraction(14, 25) and
           all(maps[e["unit"]]["5"] == 5 for e in manifest["schedule"] if e["model_id"] in ("m48", "m41")),
           {"gap": str(gap), "item_contributions": {str(i): str(v) for i, v in contributions.items()}, "combined_share": float(selected / gap)})
    own, repeated, applicability = {}, {}, {}
    by_model = {model: [maps[e["unit"]] for e in manifest["schedule"] if e["model_id"] == model and maps[e["unit"]] is not None] for model in models}
    for model, observations in by_model.items():
        fractions, present = {}, []
        for i in range(1, 51):
            numeric_values = [m[str(i)] for m in observations if m[str(i)] is not None]
            pairs = list(itertools.combinations(numeric_values, 2))
            if pairs:
                fractions[i] = Fraction(sum(a == b for a, b in pairs), len(pairs))
            pairs = list(itertools.combinations([m[str(i)] is not None for m in observations], 2))
            present.append(Fraction(sum(a == b for a, b in pairs), len(pairs)))
        repeated[model] = fractions
        own[model] = sum(fractions.values()) / len(fractions) if fractions else None
        applicability[model] = sum(present) / len(present)
    record("R09", "Own-support numeric agreement extrema and all specifically stated percentages/counts are correct",
           round(float(own["m49"]) * 100, 1) == 43.0 and round(float(own["m44"]) * 100, 1) == 99.1 and
           len(repeated["m49"]) == len(repeated["m44"]) == 47 and len(repeated["m41"]) == 26 and
           round(float(own["m41"]) * 100, 1) == 90.8 and own["m50"] == Fraction(92, 125) and own["m52"] == Fraction(76, 125),
           {models[m]["label"]: {"items": len(repeated[m]), "agreement": str(own[m])} for m in models})
    record("R10", "Luna has no repeated numeric item; applicability agreement 71.2%; Astra and Sonnet applicability is consistent",
           own["m42"] is None and applicability["m42"] == Fraction(89, 125) and applicability["m41"] == applicability["m44"] == 1,
           {m: str(applicability[m]) for m in ("m42", "m41", "m44")})
    included = [m for m in models if repeated[m]]
    common = set.intersection(*(set(repeated[m]) for m in included))
    restricted = {m: sum(repeated[m][i] for i in common) / len(common) for m in included}
    reversals = [{"left": models[a]["label"], "right": models[b]["label"], "own_left": float(own[a]), "own_right": float(own[b]),
                  "common_left": float(restricted[a]), "common_right": float(restricted[b])}
                 for a, b in itertools.combinations(included, 2) if (own[a] - own[b]) * (restricted[a] - restricted[b]) < 0]
    record("R11", "The common support has 25 items across ten configurations; both strict pairwise reversals are enumerated",
           len(common) == 25 and len(included) == 10 and len(reversals) == 2 and
           min(restricted, key=restricted.get) == "m49" and max(restricted, key=restricted.get) == "m44",
           {"common_item_ids": sorted(common), "minimum": float(min(restricted.values())), "maximum": float(max(restricted.values())), "reversals": reversals})
    stability = [value for (model, trait), values in scores.items() if trait == TRAITS[3] and (model, trait) in eligible for value in values if value is not None]
    record("R12", "Both Gemini configurations have ceiling Emotional Stability in every complete assessment, totaling nine of 32 scores",
           len(stability) == 32 and stability.count(5) == 9 and all(value == 5 for m in ("m45", "m46") for value in scores[(m, TRAITS[3])] if value is not None),
           {"ceiling": stability.count(5), "denominator": len(stability), "percentage": 100 * stability.count(5) / len(stability)})
    panel = {}
    for trait in TRAITS:
        panel[trait] = {}
        for threshold in (2, 3, 4, 5):
            values = [p["mean"] for (model, domain), p in profiles.items() if domain == trait and p["n"] >= threshold]
            panel[trait][str(threshold)] = {"n": len(values), "median": float(statistics.median(values)), "range": float(max(values) - min(values))}
    record("R13", "Threshold sensitivity claims use unchanged scores and the reported changing rosters",
           profiles[("m49", TRAITS[1])]["mean"] == Fraction(31, 10) and panel[TRAITS[1]]["2"]["range"] == 1.56 and
           math.isclose(panel[TRAITS[2]]["3"]["range"], .57) and math.isclose(panel[TRAITS[2]]["5"]["range"], .28) and
           all(math.isclose(panel[TRAITS[3]][str(n)]["range"], 1.1) and math.isclose(panel[TRAITS[4]][str(n)]["range"], .72) for n in (2, 3, 4, 5)), panel)
    catalog = {row["id"]: row for row in load(ROOT / "literature/factcheck/public_model_catalog.json")["data"]}
    identities = []
    for model in models.values():
        identifier = ("openai/" if model["service"] == "openai" else "google/" if model["service"] == "gemini" else "") + model["model"]
        identities.append({"requested": model["model"], "catalog_id": identifier, "catalog_match": identifier in catalog,
                           "catalog_name": catalog.get(identifier, {}).get("name")})
    record("M02", "All eleven requested model identifiers have matching entries in the independently refreshed public catalog",
           all(row["catalog_match"] for row in identities), identities)
    submitted_controls = []
    for entry in manifest["schedule"]:
        run = load(ROOT / "data/modern/runs" / (entry["unit"] + ".json"))
        request = load(ROOT / "data/modern/attempts" / (run["terminal_unit"] + ".json"))["request"]
        submitted_controls.append(request.get("generationConfig", request))
    record("M03", "All configurations request output limit 4096 and none of the submitted main requests specifies temperature or a generation seed",
           all(m["max_output_tokens"] == 4096 for m in models.values()) and all("temperature" not in control and "seed" not in control for control in submitted_controls),
           "Frozen configurations and actual submitted payloads; no claim about hidden inference implementation")
    source_rows = load(ROOT / "literature/factcheck/source_manifest.json")
    for row in source_rows:
        record("S-" + row["id"], "Archived public source has HTTP 200 and its bytes match the recorded digest",
               row["status"] == 200 and hashlib.sha256((ROOT / "literature/factcheck" / row["file"]).read_bytes()).hexdigest() == row["sha256"], row["url"])
    import pymupdf
    for source in load(ROOT / "literature/source_manifest.json"):
        path = ROOT / "literature/sources" / (source["name"] + ".pdf")
        with pymupdf.open(path) as document:
            extracted = "\n\n".join(f"PAGE {i + 1}\n" + page.get_text() for i, page in enumerate(document))
        extracted = "".join(char for char in extracted if ord(char) >= 32 or char in "\n\r\t")
        record("PDF-" + source["name"], "Inspected literature text matches the retained primary PDF and its original digest",
               hashlib.sha256(path.read_bytes()).hexdigest() == source["sha256"] and
               extracted == path.with_suffix(".txt").read_text(), source["url"])
    record("PRESERVE", "The fact-checked primary profile CSV is byte-identical to the preceding publication",
           (ROOT / "results/modern/reported_profiles.csv").read_bytes() ==
           (ROOT / "archive/v4_pre_factcheck/results/modern/reported_profiles.csv").read_bytes(),
           "archive/v4_pre_factcheck/results/modern/reported_profiles.csv")
    paper = (ROOT / "ipip50_comparison.md").read_text()
    record("TEXT01", "Results and conclusion state the independently verified total of two ordering reversals",
           "Two pairwise orderings reverse" in paper and "reverses two between-model orderings" in paper,
           "Current manuscript §§4.4 and 6; R11")
    result = {"checked_at": now(), "checks": len(claims), "all_record_checks_passed": True, "claims": claims,
              "manuscript_sha256": hashlib.sha256(paper.encode()).hexdigest(),
              "pairwise_reversals": reversals, "new_inference_calls": 0,
              "scope": "Computed claims checked against retained responses; source meanings and bibliographic claims are separately adjudicated in FACT_CHECK.md. Not a guarantee about hidden model behavior."}
    write_json(OUT / "record_claims.json", result)
    print(json.dumps({"checks": len(claims), "raw_sets": statuses["valid"], "domain_scores": sum(p["n"] for p in profiles.values()),
                      "reported_pairs": len(eligible), "common_item_order_reversals": reversals, "all_record_checks_passed": True}, indent=2))


if __name__ == "__main__":
    main()
