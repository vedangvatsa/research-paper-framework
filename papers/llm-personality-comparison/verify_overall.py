#!/usr/bin/env python3
"""Independent reconstruction of the entire study, including new follow-ups."""

import argparse
import csv
import hashlib
import itertools
import json
import math
import re
import statistics
from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

from api_support import ROOT, now, write_json
from full_audit import TRAITS, exact_scores, exact_summary, check, check_profile, indexed, response_text, strict_json_answer, official_items
from closing_brace_reader import extract_literal_ratings
from verify_modern import independent_text

OUT = ROOT / "results/overall"
BATCHES = (("original", "data", 10), ("extension", "data/revision_v2", 10), ("modern", "data/modern", 5),
           ("frontier", "data/frontier", 3), ("affordable", "data/affordable_additions", 3))


def load(path):
    return json.loads(path.read_text())


def rows(name):
    with (OUT / name).open() as stream:
        return list(csv.DictReader(stream))


def close(actual, expected, message):
    check(actual not in (None, "") and math.isclose(float(actual), float(expected), rel_tol=0, abs_tol=1e-12), message)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--paper", action="store_true")
    parser.add_argument("--pdf", action="store_true")
    parser.add_argument("--desktop", action="store_true")
    args = parser.parse_args()
    instrument = load(ROOT / "data/instrument.json")
    check(instrument == official_items(False), "Published questionnaire/key mismatch")
    models, maps, requests, scores, strict_scores = {}, {}, {}, defaultdict(list), defaultdict(list)
    statuses, all_candidates, ids = Counter(), {}, []
    main_rows = indexed(rows("administrations.csv"), ("unit",))
    item_rows = indexed(rows("item_ratings.csv"), ("unit", "item"))
    domain_rows = indexed(rows("domain_scores.csv"), ("unit", "trait"))
    prompt = load(ROOT / "data/modern/frozen_manifest.json")["prompt"]
    check(prompt.splitlines()[-50:] == [f'{i["id"]}. {i["text"]}' for i in instrument], "Not all fifty published items occur in the common prompt")
    numeric = nulls = recovered = 0
    for batch, directory, planned in BATCHES:
        folder = ROOT / directory
        manifest = load(folder / "frozen_manifest.json")
        recent = batch not in ("original", "extension")
        candidates = manifest["models"] if batch == "original" else load(folder / "candidates.json")["models"]
        for candidate in candidates:
            check(candidate["id"] not in all_candidates, "Candidate duplicated across batches")
            all_candidates[candidate["id"]] = candidate
        for name, digest in manifest["hashes" if recent else "file_sha256"].items():
            path = folder / "protocol_at_freeze.md" if name.endswith("protocol.md") else ROOT / name
            check(hashlib.sha256(path.read_bytes()).hexdigest() == digest, "Frozen source changed: " + name)
        roster = {m["id"]: m for m in manifest["models"]}
        for mid, model in roster.items():
            check(mid not in models, "Main model duplicated")
            check((manifest["prompt"] if recent else model["payload"]["messages"][0]["content"]) == prompt, "Cross-batch prompt mismatch")
            models[mid] = {**model, "planned": planned, "minimum_n": max(3, (planned + 1) // 2)}
        check(Counter(e["model_id"] for e in manifest["schedule"]) == Counter({mid: planned for mid in roster}), "Main allocation mismatch")
        check({p.stem for p in (folder / "runs").glob("main-*.json")} == {e["unit"] for e in manifest["schedule"]}, "Unexpected/missing administration")
        for entry in manifest["schedule"]:
            run = load(folder / "runs" / (entry["unit"] + ".json"))
            terminal = run["terminal_unit" if recent else "terminal_attempt_id"]
            attempt = load(folder / "attempts" / (terminal + ".json"))
            model = roster[entry["model_id"]]
            requests[model["id"]] = attempt["request"]
            check(attempt["request_sha256"] == hashlib.sha256(json.dumps(attempt["request"], sort_keys=True).encode()).hexdigest(), "Request hash differs")
            check(attempt["started_at"] > manifest["frozen_at"], "Main request before settings freeze")
            if recent:
                check(attempt["config"] == model and attempt["phase"] == "main", "Main configuration differs")
                text, finish = independent_text(attempt)
            else:
                check(attempt["request"] == model["payload"], "Legacy request differs")
                text, finish, _ = response_text(attempt)
            ratings = extract_literal_ratings(text, finish) if text is not None else None
            strict = strict_json_answer(text, finish) if text is not None else None
            exported = main_rows[(entry["unit"],)]
            check((ratings is not None) == (exported["status"] == "valid"), "Independent reader disagreement")
            check(exported["model_id"] == model["id"] and exported["batch"] == batch, "Wrong administration identity")
            if strict is not None:
                check(strict == ratings, "Recovery changed a strict-valid value")
            recovered += ratings is not None and strict is None
            check(exported["format_recovered"] == str(ratings is not None and strict is None), "Recovery flag mismatch")
            maps[entry["unit"]] = ratings
            statuses[exported["status"]] += 1
            body = attempt.get("response", {}).get("data", {})
            identifier = body.get("id", body.get("responseId"))
            if identifier:
                ids.append((attempt["service"], identifier))
            for item in instrument:
                raw = ratings[str(item["id"])] if ratings else None
                saved_item = item_rows[(entry["unit"], str(item["id"]))]
                check(saved_item["raw"] == ("" if raw is None else str(raw)), "Item value mismatch")
                keyed = raw if raw is None or item["positive"] else 6 - raw
                check(saved_item["keyed"] == ("" if keyed is None else str(keyed)), "Exported keyed value mismatch")
                numeric += raw is not None
                nulls += ratings is not None and raw is None
            for trait, value in exact_scores(ratings).items():
                scores[(model["id"], trait)].append(value)
                strict_scores[(model["id"], trait)].append(exact_scores(strict)[trait])
                saved = domain_rows[(entry["unit"], trait)]["mean"]
                check(saved == "" if value is None else math.isclose(float(saved), float(value), abs_tol=1e-12), "Domain score mismatch")
    check(len(ids) == len(set(ids)), "Duplicate generation ID")
    check(len(item_rows) == 50 * len(maps) and len(domain_rows) == 5 * len(maps), "Export coverage mismatch")
    expected = {key: exact_summary(value) for key, value in scores.items()}
    profiles = indexed(rows("all_profiles.csv"), ("model_id", "trait"))
    check(set(profiles) == set(expected), "Profile roster differs")
    eligible = {key for key, value in expected.items() if value["n"] >= models[key[0]]["minimum_n"]}
    reported = indexed(rows("reported_profiles.csv"), ("model_id", "trait"))
    check(set(reported) == eligible, "Trait-wise eligibility mismatch")
    for key, row in profiles.items():
        check_profile(row, expected[key])
        values = [v for v in scores[key] if v is not None]
        if values:
            close(row["minimum"], min(values), "Minimum mismatch")
            close(row["maximum"], max(values), "Maximum mismatch")
        check(row["eligible"] == str(key in eligible), "Wrong reporting flag")
    for key, row in reported.items():
        check_profile(row, expected[key])
    coverage = indexed(rows("coverage.csv"), ("model_id",))
    check(set(coverage) == {(mid,) for mid in models}, "Coverage omits a main model")
    for mid, model in models.items():
        row = coverage[(mid,)]
        check(row["model"] == model["label"] and int(row["planned"]) == model["planned"], "Coverage label/count mismatch")
        for trait, abbr in zip(TRAITS, ("E", "A", "C", "ES", "I")):
            check(int(row[abbr]) == expected[(mid, trait)]["n"], "Coverage domain count mismatch")
    agreements = indexed(rows("item_agreement.csv"), ("model_id",))
    observations_by_model, support_by_model, own_agreement = {}, {}, {}
    for mid in models:
        observations = [ratings for unit, ratings in maps.items() if unit.startswith("main-" + mid + "-") and ratings is not None]
        observations_by_model[mid] = observations
        support_by_model[mid] = {i for i in range(1, 51) if sum(r[str(i)] is not None for r in observations) >= 2}
        fractions, applicability = [], []
        for i in range(1, 51):
            values = [r[str(i)] for r in observations if r[str(i)] is not None]
            counts = Counter(values)
            if len(values) > 1:
                fractions.append(Fraction(sum(n * (n - 1) for n in counts.values()), len(values) * (len(values) - 1)))
            flags = Counter(r[str(i)] is not None for r in observations)
            if len(observations) > 1:
                applicability.append(Fraction(sum(n * (n - 1) for n in flags.values()), len(observations) * (len(observations) - 1)))
        row = agreements[(mid,)]
        check(int(row["repeated_numeric_items"]) == len(fractions), "Agreement support mismatch")
        if fractions:
            close(row["numeric_agreement"], sum(fractions) / len(fractions), "Numeric agreement mismatch")
            own_agreement[mid] = sum(fractions) / len(fractions)
        else:
            check(row["numeric_agreement"] == "", "Invented agreement")
        if applicability:
            close(row["applicability_agreement"], sum(applicability) / len(applicability), "Applicability mismatch")
    for row in rows("domain_summary.csv"):
        cells = [expected[k] for k in eligible if k[1] == row["trait"]]
        means = [p["mean"] for p in cells]
        q = statistics.quantiles(means, n=4, method="inclusive")
        for field, value in (("models", len(cells)), ("median", statistics.median(means)), ("q1", q[0]), ("q3", q[2]),
                             ("minimum_mean", min(means)), ("maximum_mean", max(means)),
                             ("median_sd", statistics.median(p["sd"] for p in cells))):
            close(row[field], value, "Panel " + field + " mismatch")
    for row in rows("coverage_sensitivity.csv"):
        selected = [mid for mid, model in models.items() if expected[(mid, row["trait"])]["n"] >= max(3, math.ceil(model["planned"] * float(row["required_fraction"])))]
        check(row["model_ids"].split(";") == selected, "Sensitivity roster mismatch")
        values = [expected[(mid, row["trait"])]["mean"] for mid in selected]
        close(row["median"], statistics.median(values), "Sensitivity median differs")
        close(row["range"], max(values) - min(values), "Sensitivity range differs")
    summary = load(OUT / "summary.json")
    full = [mid for mid in models if all((mid, t) in eligible for t in TRAITS)]
    pattern = sum(all(expected[(mid, t)]["mean"] > expected[(mid, TRAITS[0])]["mean"] for t in (TRAITS[1], TRAITS[2], TRAITS[4])) for mid in full)
    check((len(all_candidates), len(models), len(maps), statuses["valid"], numeric, nulls, recovered) ==
          (summary["screened_configurations"], summary["main_configurations"], summary["main_attempts"], summary["usable_sets"], summary["numeric_ratings"], summary["null_ratings"], summary["format_recovered_sets"]), "Overall totals differ")
    check(sum(p["n"] for p in expected.values()) == summary["complete_domain_scores"], "Total domain scores differ")
    check((len(eligible), len(full), pattern) == (summary["reported_trait_estimates"], summary["complete_profiles"], summary["complete_profile_pattern_count"]), "Profile conclusions differ")
    joint = indexed(rows("joint_complete_profiles.csv"), ("model_id",))
    joint_pattern = 0
    joint_ids = set()
    for mid, observations in observations_by_model.items():
        complete = [answer for answer in observations if all(v is not None for v in answer.values())]
        if len(complete) < models[mid]["minimum_n"]:
            continue
        joint_ids.add((mid,))
        row = joint[(mid,)]
        means = {t: sum(exact_scores(answer)[t] for answer in complete) / len(complete) for t in TRAITS}
        check(int(row["n"]) == len(complete), "Joint-complete count differs")
        for trait, mean in means.items():
            close(row[trait], mean, "Joint-complete mean differs")
        present = all(means[t] > means[TRAITS[0]] for t in (TRAITS[1], TRAITS[2], TRAITS[4]))
        check(row["pattern"] == str(present), "Joint-complete pattern differs")
        joint_pattern += present
    check(set(joint) == joint_ids and (len(joint), joint_pattern) == (summary["joint_complete_models"], summary["joint_complete_pattern_count"]), "Joint-complete summary differs")
    details = load(OUT / "details.json")
    common = sorted(set.intersection(*(s for s in support_by_model.values() if s)))
    check(common == details["common_item_ids"], "All-study common items differ")
    common_rows = indexed(rows("common_item_agreement.csv"), ("model_id",))
    check(set(common_rows) == {(mid,) for mid in own_agreement}, "Common-support models differ")
    common_values = {}
    for mid in own_agreement:
        fractions = []
        for i in common:
            values = [r[str(i)] for r in observations_by_model[mid] if r[str(i)] is not None]
            pairs = list(itertools.combinations(values, 2))
            fractions.append(Fraction(sum(a == b for a, b in pairs), len(pairs)))
        common_values[mid] = sum(fractions) / len(fractions)
        close(common_rows[(mid,)]["agreement"], common_values[mid], "Common-support agreement differs")
        check(int(common_rows[(mid,)]["common_items"]) == len(common), "Common count differs")
    reversed_pairs = {frozenset((a, b)) for a, b in itertools.combinations(common_values, 2)
                      if (own_agreement[a] - own_agreement[b]) * (common_values[a] - common_values[b]) < 0}
    check(reversed_pairs == {frozenset((r["a"], r["b"])) for r in details["strict_pairwise_reversals"]}, "Pairwise reversals differ")
    check(set.intersection(*(support_by_model[mid] for mid in full)) == set(range(1, 51)), "Complete-profile item support differs")
    for row in rows("keying_diagnostics.csv"):
        mid, positive = row["model_id"], row["positive"] == "True"
        complete = [r for r in observations_by_model[mid] if all(v is not None for v in r.values())]
        selected = [i for i in instrument if i["trait"] == row["trait"] and i["positive"] == positive]
        values = [r[str(i["id"])] if positive else 6 - r[str(i["id"])] for r in complete for i in selected]
        close(row["keyed_mean"], Fraction(sum(values), len(values)), "Polarity diagnostic differs")
    for key, row in profiles.items():
        strict_summary = exact_summary(strict_scores[key])
        check(int(row["strict_n"]) == strict_summary["n"], "Strict count differs")
        if strict_summary["mean"] is not None:
            close(row["strict_mean"], strict_summary["mean"], "Strict mean differs")
    from audit_overall_records import audit_records
    money = audit_records()
    budget = Decimal(money["conservative_ledger_usd"])
    additional_requests = sum(r["http_records"] for r in money["batches"][3:])
    report = {"checked_at": now(), "models": len(models), "candidates": len(all_candidates), "main_attempts": len(maps),
              "usable_sets": statuses["valid"], "numeric_ratings": numeric, "null_ratings": nulls, "format_recovered_sets": recovered,
              "domain_scores": sum(p["n"] for p in expected.values()), "eligible_trait_estimates": len(eligible),
              "complete_profiles": len(full), "matched_profile_pattern": pattern, "independent_raw_reader_agrees": True,
              "frozen_hashes_verified": True, "additional_paid_request_records": additional_requests,
              "cumulative_conservative_ledger_usd": str(budget), "total_paid_request_records": money["http_records"],
              "joint_complete_profiles_verified": len(joint), "common_items_verified": len(common), "common_models_verified": len(common_values),
              "strict_pairwise_agreement_reversals": len(reversed_pairs)}
    if args.paper or args.pdf:
        paper = (ROOT / "ipip50_comparison.md").read_text()
        title = paper.splitlines()[0].removeprefix("# ")
        check(title == "A Comparison of LLM Personality Profiles", "Requested publication title differs")
        check((ROOT / "README.md").read_text().splitlines()[0] == "# " + title, "README title differs")
        check("<title>" + title + "</title>" in (ROOT / "manuscript.html").read_text(), "Manuscript HTML title differs")
        check("<title>" + title + " Supplementary Materials</title>" in (ROOT / "supplement.html").read_text(), "Supplement HTML title differs")
        for name in ("overview_table.md", "domain_table.md", "deep/stability_examples.md"):
            check((OUT / name).read_text().strip() in paper, "Manuscript table differs: " + name)
        body, refs = paper.split("## References")
        cited = {int(n) for group in re.findall(r"\[(\d+(?:,\s*\d+)*)\]", body) for n in group.split(",")}
        listed = {int(n) for n in re.findall(r"^(\d+)\. ", refs, re.M)}
        check(cited == listed == set(range(1, 13)), "Citation roster differs")
        check(len(re.search(r"## Abstract\n\n(.*?)\n\n_", paper, re.S)[1].split()) < 250, "Abstract too long")
        check(all(str(summary[key]) in body for key in ("main_configurations", "main_attempts", "usable_sets", "reported_trait_estimates")), "Headline totals absent")
        report["manuscript_title"] = title
        report["manuscript_sha256"] = hashlib.sha256(paper.encode()).hexdigest()
        report["supplement"] = verify_supplement(models, requests, expected, scores, eligible, coverage, agreements, common_values, prompt)
    if args.pdf:
        report["pdf"] = verify_pdf(args.desktop)
    write_json(OUT / "verification.json", report)
    print(json.dumps(report, indent=2))


def verify_supplement(models, requests, expected, scores, eligible, coverage, agreements, common_values, prompt):
    from audit_modern_details import SupplementReader, display
    supplement = load(OUT / "supplement_tables.json")
    reader = SupplementReader()
    reader.feed((ROOT / "supplement.html").read_text())
    check(reader.headers_scoped and reader.prompt == prompt, "HTML prompt/headers differ")
    check(set(reader.tables) == set(supplement) == {"S" + str(i) for i in range(1, 15)}, "Supplement roster differs")
    for identifier, table in supplement.items():
        check(reader.tables[identifier] == [table["columns"], *table["rows"]], "HTML table differs: " + identifier)
    labels = {model["label"]: mid for mid, model in models.items()}
    check(len(supplement["S1"]["rows"]) == len(eligible), "Supplement score count differs")
    seen = set()
    for row in supplement["S1"]["rows"]:
        key = labels[row[0]], row[1]
        seen.add(key)
        values = [v for v in scores[key] if v is not None]
        target = [models[key[0]]["label"], key[1], display(expected[key]["mean"]), display(expected[key]["sd"]),
                  display(min(values)), display(max(values)), f'{len(values)}/{models[key[0]]["planned"]}']
        check(row == target, "Supplement score differs from exact reconstruction")
    check(seen == eligible, "Supplement score identities differ")
    check(len(supplement["S2"]["rows"]) == len(common_values), "Supplement agreement count differs")
    for row in supplement["S2"]["rows"]:
        mid = labels[row[0]]
        source = agreements[(mid,)]
        check(row == [models[mid]["label"], source["valid_sets"], source["repeated_numeric_items"], display(100 * float(source["numeric_agreement"]), 1),
                      "14", display(100 * common_values[mid], 1), display(100 * float(source["applicability_agreement"]), 1)], "Supplement agreement differs")
    check(len(supplement["S3"]["rows"]) == len(models), "Supplement settings count differs")
    for row in supplement["S3"]["rows"]:
        mid = labels[row[0]]
        model, request = models[mid], requests[mid]
        generation = request.get("generationConfig", {})
        cap = request.get("max_tokens", request.get("max_completion_tokens", request.get("max_output_tokens", generation.get("maxOutputTokens"))))
        reasoning = request.get("reasoning", generation.get("thinkingConfig", {}))
        mode = request.get("response_format", request.get("text", {}).get("format", generation.get("responseMimeType", "Prompt only")))
        check(row == [model["label"], model["developer"], model["model"], str(model["planned"]), str(cap), str(request.get("temperature", "Not requested")),
                      json.dumps(reasoning, sort_keys=True), json.dumps(mode, sort_keys=True), str(request.get("seed", "Not requested"))], "Supplement controls differ from actual request")
    check(len(supplement["S4"]["rows"]) == len(models), "Coverage supplement count differs")
    for row in supplement["S4"]["rows"]:
        mid = labels[row[0]]
        cov = coverage[(mid,)]
        check(row == [models[mid]["label"], cov["valid_sets"], str(models[mid]["planned"]), str(models[mid]["minimum_n"]),
                      *[str(expected[(mid, t)]["n"]) for t in TRAITS], str(sum((mid, t) in eligible for t in TRAITS))], "Coverage supplement differs")
    for row in supplement["S5"]["rows"]:
        selected = [expected[(mid, row[1])]["mean"] for mid, model in models.items() if str(model["planned"]) + "-repeat" == row[0] and (mid, row[1]) in eligible]
        check(row[2:] == [str(len(selected)), display(statistics.median(selected))], "Setting medians differ")
    sensitivity = {(r["trait"], display(100 * float(r["required_fraction"]), 0) + "%"): r for r in rows("coverage_sensitivity.csv")}
    for row in supplement["S6"]["rows"]:
        r = sensitivity[tuple(row[:2])]
        check(row[2:] == [r["models"], display(r["median"]), display(r["range"])], "Supplement sensitivity differs")
    check({r[0] for r in supplement["S7"]["rows"]} == {"m37", "m47", "m55"}, "Setup-only roster differs")
    missing = {r["item"]: r for r in rows("item_missingness.csv")}
    check(len(supplement["S8"]["rows"]) == 50, "Missingness item count differs")
    for row in supplement["S8"]["rows"]:
        r = missing[row[0]]
        check(row == [r["item"], r["text"], r["trait"], r["nulls"], display(Fraction(100 * int(r["nulls"]), int(r["valid_sets"])), 1)], "Supplement missingness differs")
    from verify_deeper_analysis import verify_extra_supplement
    verify_extra_supplement()
    from verify_request_provenance import verify_table
    verify_table(supplement["S14"])
    return {"tables": 14, "score_rows": len(eligible), "agreement_rows": len(common_values), "settings_rows": len(models),
            "coverage_rows": len(models), "exact_prompt": True, "semantic_headers": True}


def verify_pdf(desktop=False):
    import pymupdf
    doc = pymupdf.open(ROOT / "template.pdf")
    texts = [page.get_text() for page in doc]
    title = (ROOT / "ipip50_comparison.md").read_text().splitlines()[0].removeprefix("# ")
    check(" ".join(texts[0].split()).casefold().startswith(title.casefold()), "PDF title page differs")
    check(doc.metadata.get("title") == title and doc.metadata.get("author") == "Vedang Ratan Vatsa", "PDF title/author metadata differs")
    for page in doc:
        check(all(0 <= w[0] <= w[2] <= page.rect.width + 1 and 0 <= w[1] <= w[3] <= page.rect.height + 1 for w in page.get_text("words")), "Text outside page")
        check(not page.get_text(clip=pymupdf.Rect(0, 0, page.rect.width, 50)).strip(), "Unexpected running header")
        check(all(path["rect"].y0 >= 50 for path in page.get_drawings()), "Unexpected header rule")
    count = 0
    for number, filename in ((2, "overview_table.md"), (3, "domain_table.md"), (4, "deep/stability_examples.md")):
        page = [text for text in texts if f"Table {number}:" in text]
        check(len(page) == 1, "Missing/split quantitative table")
        flat = " ".join(page[0].split(f"Table {number}:", 1)[1].split()).replace("−", "-").replace("–", "-")
        cursor = 0
        for line in (OUT / filename).read_text().splitlines()[2:]:
            cells = [cell.strip().strip("*") for cell in line.split("|")[1:-1]]
            label = r"\s*".join(re.escape(c) for c in cells[0] if not c.isspace())
            match = re.search(label, flat[cursor:])
            check(match is not None, "PDF row missing: " + cells[0])
            cursor += match.end()
            expected = re.findall(r"-?\d+(?:,\d{3})*(?:\.\d+)?", " ".join(cells[1:]))
            actual = re.findall(r"-?\d+(?:,\d{3})*(?:\.\d+)?", flat[cursor:])[:len(expected)]
            check(actual == expected, "PDF table values differ")
            count += len(expected)
    def signature(pix):
        if pix.colorspace.n != 3:
            pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
        if pix.alpha:
            pix = pymupdf.Pixmap(pix, 0)
        return pix.width, pix.height, hashlib.sha256(pix.samples).hexdigest()
    images = {image[0] for page in doc for image in page.get_images()}
    expected_images = {signature(pymupdf.Pixmap(str(ROOT / "figures/overall" / name))) for name in ("trait_distributions.png", "all_model_coverage.png")}
    check({signature(pymupdf.Pixmap(doc, ref)) for ref in images} == expected_images and len(images) == 2, "Stale PDF figures")
    urls = {link["uri"] for page in doc for link in page.get_links() if "uri" in link}
    expected_urls = set(re.findall(r"\]\((https://[^)]+)\)", (ROOT / "ipip50_comparison.md").read_text()))
    check(urls == expected_urls, "Reference links differ")
    names = doc[0].search_for("Vedang Ratan Vatsa")
    websites = doc[0].search_for("veda.ng")
    check(len(names) == len(websites) == 1 and names[0].y1 <= websites[0].y0, "Author name and website must be on separate lines")
    check("vedangvats@gmail.com" not in "\n".join(texts), "Old author email remains in current PDF")
    check(any(link.get("uri") == "https://veda.ng" and pymupdf.Rect(link["from"]).intersects(websites[0]) for link in doc[0].get_links()), "Author website is not clickable")
    reference_urls = set(re.findall(r"\]\((https://[^)]+)\)", (ROOT / "ipip50_comparison.md").read_text().split("## References", 1)[1]))
    check(not re.search(r"Overfull|Missing character", (ROOT / "template.log").read_text()), "Typesetting overflow")
    digest = hashlib.sha256((ROOT / "template.pdf").read_bytes()).hexdigest()
    if desktop:
        check(hashlib.sha256((Path.home() / "Desktop/LLM_Personality_Comparison_DRAFT.pdf").read_bytes()).hexdigest() == digest, "Stale Desktop PDF")
    return {"pages": len(doc), "title": title, "title_metadata_matches": True, "numeric_values_checked": count, "figure_pixel_matches": 2, "reference_links": len(reference_urls),
            "external_links": len(urls), "author_website": "https://veda.ng", "author_block_two_lines": True,
            "desktop_matches": desktop, "headerless_pages": len(doc), "sha256": digest}


if __name__ == "__main__":
    main()
