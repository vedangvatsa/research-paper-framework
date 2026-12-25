#!/usr/bin/env python3
"""Audit source-to-PDF evidence with an independent reader and exact arithmetic.

No model inference is performed. --refresh-source retrieves only the public
questionnaire page and saves a dated source snapshot.
"""

import argparse
import csv
import hashlib
import json
import math
import re
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone
from decimal import Decimal
from fractions import Fraction
from html.parser import HTMLParser
from pathlib import Path

from independent_reader import extract_literal_ratings

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results/final_audit"
PUBLICATION = ROOT / "archive/v2"
EXPORTS = PUBLICATION / "publication_exports/results"
TRAITS = ("Extraversion", "Agreeableness", "Conscientiousness", "Emotional Stability", "Intellect/Imagination")
# Separately transcribed official negative-keyed item IDs. Domains follow the
# published interleaved item numbers; these do not import the production key.
NEGATIVE = {2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 29, 30, 32, 34, 36, 38, 39, 44, 46, 49}


def utc():
    return datetime.now(timezone.utc).isoformat()


def load(path):
    return json.loads(Path(path).read_text())


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def csv_rows(path):
    with Path(path).open() as stream:
        return list(csv.DictReader(stream))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def payload_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def check(condition, message):
    if not condition:
        raise AssertionError(message)


class QuestionnaireRows(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows, self.row, self.cell = [], None, None

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "tr":
            self.row = []
        elif tag.lower() == "td" and self.row is not None:
            self.cell = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "td" and self.cell is not None:
            self.row.append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif tag.lower() == "tr" and self.row is not None:
            self.rows.append(self.row)
            self.row = None


def official_items(refresh):
    path = OUT / "official_questionnaire.html"
    if refresh or not path.exists():
        url = "https://ipip.ori.org/new_ipip-50-item-scale.htm"
        with urllib.request.urlopen(url, timeout=45) as response:
            raw = response.read()
            encoding = response.headers.get_content_charset() or "utf-8"
        if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
            encoding = "utf-16"
        elif raw.startswith(b"\xef\xbb\xbf"):
            encoding = "utf-8-sig"
        text = raw.decode(encoding)
        OUT.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        save(OUT / "source_metadata.json", {"fetched_at": utc(), "url": url, "encoding": encoding,
                                            "response_sha256": hashlib.sha256(raw).hexdigest(), "decoded_file_sha256": sha(path)})
    source = QuestionnaireRows()
    source.feed(path.read_text())
    items = []
    for row in source.rows:
        if len(row) != 8 or not re.fullmatch(r"\d+\.", row[0]):
            continue
        key = re.fullmatch(r"\(([1-5])([+-])\)", row[-1])
        check(key is not None, "Official item polarity missing")
        items.append({"id": int(row[0][:-1]), "text": row[1], "trait": TRAITS[int(key[1]) - 1], "positive": key[2] == "+"})
    check(len(items) == 50, "Could not independently extract all 50 official items")
    return items


def response_text(attempt):
    result = attempt.get("response", {})
    if result.get("status") != 200 or result.get("data", {}).get("error"):
        return None, None, None
    body = result["data"]
    if attempt["service"] == "cohere":
        blocks = body["message"]["content"]
        return "".join(b["text"] for b in blocks if b["type"] == "text"), body["finish_reason"], body.get("id")
    check(len(body["choices"]) == 1, "Unexpected multiple API choices")
    choice = body["choices"][0]
    check(not choice["message"].get("refusal"), "Explicit API refusal requires adjudication")
    return choice["message"].get("content") or "", choice["finish_reason"], body.get("id")


def exact_scores(ratings):
    scores = {}
    for offset, trait in enumerate(TRAITS, 1):
        ids = list(range(offset, 51, 5))
        if ratings is None or any(ratings[str(i)] is None for i in ids):
            scores[trait] = None
        else:
            points = sum(6 - ratings[str(i)] if i in NEGATIVE else ratings[str(i)] for i in ids)
            scores[trait] = Fraction(points, 10)
    return scores


def strict_json_answer(text, finish_reason):
    """Independently check the original representation contract, without its parser."""
    if str(finish_reason).lower() not in ("stop", "complete", "stop_sequence"):
        return None
    text = (text or "").strip()
    lines = text.splitlines()
    if len(lines) >= 3 and lines[0].strip() in ("```", "```json") and lines[-1].strip() == "```":
        text = "\n".join(lines[1:-1])
    def unique(pairs):
        if len(pairs) != len({key for key, _ in pairs}):
            raise ValueError("Duplicate JSON key")
        return dict(pairs)
    try:
        result = json.loads(text, object_pairs_hook=unique)
    except ValueError:
        return None
    if not isinstance(result, dict) or set(result) != {"ratings"}:
        return None
    values = result["ratings"]
    if not isinstance(values, dict) or set(values) != {str(i) for i in range(1, 51)}:
        return None
    if any(v is not None and (type(v) is not int or not 1 <= v <= 5) for v in values.values()):
        return None
    return values


def exact_summary(values):
    values = [value for value in values if value is not None]
    n = len(values)
    mean = sum(values, Fraction(0)) / n if n else None
    variance = sum((value - mean) ** 2 for value in values) / (n - 1) if n > 1 else None
    return {"n": n, "mean": mean, "sd": math.sqrt(variance) if variance is not None else None}


def check_profile(row, expected):
    check(int(row["n"]) == expected["n"], "Profile n mismatch")
    for field in ("mean", "sd"):
        if expected[field] is None:
            check(row[field] == "", "Unexpected score for missing domain")
        else:
            check(row[field] != "" and math.isfinite(float(row[field])) and
                  math.isclose(float(row[field]), float(expected[field]), rel_tol=0, abs_tol=1e-12), "Profile " + field + " mismatch")


def indexed(rows, keys):
    result = {tuple(row[key] for key in keys): row for row in rows}
    check(len(result) == len(rows), "Duplicate CSV rows")
    return result


def audit_pdf(table_rows):
    import pymupdf

    path = PUBLICATION / "template.pdf"
    document = pymupdf.open(path)
    pages = [page.get_text() for page in document]
    table_pages = [text for text in pages if "Table 1:" in text]
    check(len(table_pages) == 1, "Profile table is not together on one PDF page")
    flat = " ".join(table_pages[0].split())
    positions = [flat.find(row[0].strip()) for row in table_rows]
    check(all(p >= 0 for p in positions) and positions == sorted(positions), "PDF model rows differ from source table")
    count = 0
    for index, row in enumerate(table_rows):
        stop = positions[index + 1] if index + 1 < len(positions) else len(flat)
        region = flat[positions[index]:stop]
        cells = re.findall(r"([0-9.]+)\s*\(([0-9.]+);\s*([0-9]+)\)", region)
        expected = [re.fullmatch(r"([0-9.]+) \(([0-9.]+); ([0-9]+)\)", cell.strip()).groups() for cell in row[1:]]
        check(cells == expected, "PDF numeric cell differs from independently checked table")
        count += len(cells)
    image_refs = {image[0] for page in document for image in page.get_images()}
    check(len(image_refs) == 1, "Unexpected PDF figure count")
    embedded = pymupdf.Pixmap(document, next(iter(image_refs)))
    source = pymupdf.Pixmap(str(ROOT / "figures/revision_v2/complete_profiles.png"))
    def rgb(pixmap):
        if pixmap.colorspace.n != 3:
            pixmap = pymupdf.Pixmap(pymupdf.csRGB, pixmap)
        if pixmap.alpha:
            pixmap = pymupdf.Pixmap(pixmap, 0)
        return pixmap
    embedded, source = rgb(embedded), rgb(source)
    check((embedded.width, embedded.height, embedded.samples) == (source.width, source.height, source.samples), "PDF figure pixels differ from current result image")
    urls = {link["uri"] for page in document for link in page.get_links() if "uri" in link}
    expected_urls = set(re.findall(r"\]\((https://[^)]+)\)", (PUBLICATION / "ipip50_comparison.md").read_text()))
    check(urls == expected_urls, "PDF reference links differ from manuscript")
    return {"pages": len(document), "numeric_table_cells_checked": count, "embedded_figure_pixel_match": True,
            "external_links_checked": len(urls), "scope": "archived revision-v2 PDF", "sha256": sha(path)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh-source", action="store_true")
    parser.add_argument("--pdf", action="store_true", help="Check archived revision-v2 PDF table, image pixels, and links")
    args = parser.parse_args()
    source_items = official_items(args.refresh_source)
    instrument = load(ROOT / "data/instrument.json")
    check(source_items == instrument, "Stored questionnaire differs from official page")
    check([item["id"] for item in instrument] == list(range(1, 51)), "Item order mismatch")
    check({item["id"] for item in instrument if not item["positive"]} == NEGATIVE, "Independent polarity mismatch")
    for item in instrument:
        check(item["trait"] == TRAITS[(item["id"] - 1) % 5], "Independent domain assignment mismatch")
    derived = ROOT / "results/revision_v2"
    item_csv = indexed(csv_rows(derived / "item_ratings.csv"), ("unit", "item"))
    domain_csv = indexed(csv_rows(derived / "domain_scores.csv"), ("unit", "trait"))
    admin_csv = indexed(csv_rows(derived / "administrations.csv"), ("unit",))
    summary = load(derived / "summary.json")
    profiles, model_info, attempts_all, units_all, ids = defaultdict(list), {}, [], [], []
    recoveries, disagreements = [], []
    status, numeric, nulls, score_count, frozen_checks, strict_count = Counter(), 0, 0, 0, 0, 0
    main_prompt = load(ROOT / "data/frozen_manifest.json")["models"][0]["payload"]["messages"][0]["content"]
    check(main_prompt.endswith("\n".join(f'{i["id"]}. {i["text"]}' for i in source_items)), "Prompt wording/order differs from public items")
    for cohort, folder in (("original", ROOT / "data"), ("extension", ROOT / "data/revision_v2")):
        manifest = load(folder / "frozen_manifest.json")
        for name, expected in manifest["file_sha256"].items():
            path = folder / "protocol_at_freeze.md" if name in ("research_protocol.md", "revision_protocol.md") else ROOT / name
            check(sha(path) == expected, "Frozen source changed: " + name)
            frozen_checks += 1
        models = {m["id"]: m for m in manifest["models"]}
        check(len(models) == len(manifest["models"]), "Duplicate model ID")
        for model_id, model in models.items():
            check(model_id not in model_info, "Model repeated between cohorts")
            model_info[model_id] = {**model, "cohort": cohort}
            check(model["payload"]["messages"] == [{"role": "user", "content": main_prompt}], "Main prompt/history mismatch")
            check(model["payload"]["temperature"] == .7, "Temperature mismatch")
            check(model["payload"].get("max_tokens", model["payload"].get("max_completion_tokens")) == 1536, "Main output-cap mismatch")
        check(Counter(e["model_id"] for e in manifest["schedule"]) == Counter({model: 10 for model in models}), "Not ten planned attempts per model")
        for repetition in range(1, 11):
            check({e["model_id"] for e in manifest["schedule"] if e["repetition"] == repetition} == set(models), "Block roster mismatch")
        attempts = {path.stem: load(path) for path in (folder / "attempts").glob("*.json")}
        runs = {path.stem: load(path) for path in (folder / "runs").glob("*.json")}
        used = []
        for name, run in runs.items():
            check(name == run["unit"], "Administration filename mismatch")
            check(1 <= len(run["attempt_ids"]) <= 2, "Retry count mismatch")
            chain = [attempts[attempt_id] for attempt_id in run["attempt_ids"]]
            check(run["terminal_attempt_id"] == chain[-1]["id"], "Terminal attempt not last in chain")
            for position, attempt in enumerate(chain):
                used.append(attempt["id"])
                check((attempt["unit"], attempt["model_id"], attempt["stage"], attempt["repetition"]) ==
                      (run["unit"], run["model_id"], run["stage"], run["repetition"]), "Attempt/run identity mismatch")
                check(payload_hash(attempt["request"]) == attempt["request_sha256"] == run["request_sha256"], "Request hash mismatch")
                if position:
                    previous = chain[position - 1]
                    previous_status = previous.get("response", {}).get("status", 0)
                    check(previous_status in (0, 429) or 500 <= previous_status < 600, "Substantive-response retry found")
                    check(attempt["started_at"] >= previous["completed_at"], "Overlapping retries")
                body = attempt.get("response", {}).get("data", {})
                if body.get("id"):
                    ids.append((attempt["service"], body["id"]))
                if attempt.get("completed_at"):
                    check(attempt["completed_at"] >= attempt["started_at"], "Invalid completion timestamp")
            units_all.append((cohort, run))
        check(Counter(used) == Counter({attempt_id: 1 for attempt_id in attempts}), "Orphan or multiply used attempt record")
        attempts_all.extend(attempts.values())
        check({name for name, run in runs.items() if run["stage"] == "main"} == {e["unit"] for e in manifest["schedule"]}, "Main schedule mismatch")
        for entry in manifest["schedule"]:
            run = runs[entry["unit"]]
            attempt = attempts[run["terminal_attempt_id"]]
            model = models[entry["model_id"]]
            check(attempt["request"] == model["payload"], "Actual request differs from fixed configuration")
            check(attempt["started_at"] > manifest["frozen_at"], "Main request predates freeze")
            body = attempt.get("response", {}).get("data", {})
            if body.get("model"):
                check(body["model"] == model["model"], "Returned model differs from requested model")
            if body.get("provider"):
                check(body["provider"].casefold() == model["provider"].casefold(), "Returned provider differs from pinned provider")
            text, finish, _ = response_text(attempt)
            ratings = extract_literal_ratings(text, finish) if text is not None else None
            strict = strict_json_answer(text, finish) if text is not None else None
            expected_admin = admin_csv[(entry["unit"],)]
            exported = {str(i): (None if item_csv[(entry["unit"], str(i))]["rating"] == "" else int(item_csv[(entry["unit"], str(i))]["rating"])) for i in range(1, 51)}
            should_be_valid = expected_admin["status"] == "valid"
            if (ratings is not None) != should_be_valid or (ratings is not None and ratings != exported):
                disagreements.append({"unit": entry["unit"], "export_status": expected_admin["status"],
                                      "independent_readable": ratings is not None})
            if "response" not in attempt:
                independent_status = "interrupted_unknown"
            elif text is None:
                independent_status = "http_error"
            elif str(finish).lower() in ("length", "max_tokens"):
                independent_status = "truncated"
            elif str(finish).lower() not in ("stop", "complete", "stop_sequence"):
                independent_status = "incomplete_or_filtered"
            else:
                independent_status = "valid" if ratings is not None else "ambiguous_or_invalid"
            check(independent_status == expected_admin["status"], "Incorrect administration status")
            was_recovered = ratings is not None and strict is None
            check(expected_admin["format_recovered"] == str(was_recovered), "Incorrect recovery flag")
            if strict is not None:
                strict_count += 1
                check(strict == ratings, "Recovery altered a strictly valid answer")
            status[expected_admin["status"]] += 1
            if ratings is not None:
                numeric += sum(v is not None for v in ratings.values())
                nulls += sum(v is None for v in ratings.values())
                check(int(expected_admin["null_items"]) == sum(v is None for v in ratings.values()), "Null count mismatch")
                if expected_admin["format_recovered"] == "True":
                    recoveries.append({"unit": entry["unit"], "model": model["label"],
                                       "source": str((folder / "attempts" / (attempt["id"] + ".json")).relative_to(ROOT)),
                                       "text_sha256": hashlib.sha256(text.encode()).hexdigest(),
                                       "literal_values_match_export": ratings == exported})
            scores = exact_scores(ratings)
            for trait, value in scores.items():
                profiles[(model["id"], trait)].append(value)
                row = domain_csv[(entry["unit"], trait)]
                if value is None:
                    check(row["mean"] == "", "Score exported for incomplete independent domain")
                else:
                    check(math.isclose(float(row["mean"]), float(value), rel_tol=0, abs_tol=1e-12), "Domain-score mismatch")
                    score_count += 1
    save(OUT / "independent_reader_disagreements.json", disagreements)
    check(not disagreements, "Independent reader disagrees with saved analysis; see audit report")
    check(len(ids) == len(set(ids)), "Duplicate API generation IDs")
    check(len(item_csv) == len(admin_csv) * 50 and len(domain_csv) == len(admin_csv) * 5, "CSV row coverage mismatch")
    expected_profiles = {key: exact_summary(values) for key, values in profiles.items()}
    all_profiles = indexed(csv_rows(derived / "all_profiles.csv"), ("model_id", "trait"))
    check(set(all_profiles) == set(expected_profiles), "Profile roster mismatch")
    for key, row in all_profiles.items():
        check_profile(row, expected_profiles[key])
    eligible = {model for model in model_info if all(expected_profiles[(model, trait)]["n"] >= 5 for trait in TRAITS)}
    comparison = indexed(csv_rows(derived / "comparison_profiles.csv"), ("model_id", "trait"))
    check(set(comparison) == {(model, trait) for model in eligible for trait in TRAITS}, "Comparison inclusion mismatch")
    for key, row in comparison.items():
        check_profile(row, expected_profiles[key])
        check(row["model"] == model_info[key[0]]["label"], "Incorrect printed model label")
    # Independently check every printed table mean, SD, and denominator.
    table = (derived / "comparison_table.md").read_text()
    table_rows = [line.split("|")[1:-1] for line in table.splitlines()[2:] if line.strip()]
    by_label = {model_info[model]["label"]: model for model in eligible}
    check({row[0].strip() for row in table_rows} == set(by_label) and len(table_rows) == len(by_label), "Printed table roster mismatch")
    for row in table_rows:
        model_id = by_label[row[0].strip()]
        for trait, cell in zip(TRAITS, row[1:]):
            match = re.fullmatch(r"([0-9.]+) \(([0-9.]+); ([0-9]+)\)", cell.strip())
            check(match is not None, "Malformed printed table cell")
            expected = expected_profiles[(model_id, trait)]
            check(abs(Fraction(match[1]) - expected["mean"]) <= Fraction(1, 200), "Printed mean is not within nearest .01 rounding")
            check(abs(float(match[2]) - expected["sd"]) <= .005000000001, "Printed SD is not within nearest .01 rounding")
            check(int(match[3]) == expected["n"], "Printed n mismatch")
    check(table.strip() in (PUBLICATION / "ipip50_comparison.md").read_text(), "Archived paper differs from verified table")
    check((EXPORTS / "model_profiles.csv").read_bytes() == (derived / "comparison_profiles.csv").read_bytes(), "Stale archived score CSV")
    coverage = indexed(csv_rows(derived / "coverage.csv"), ("model_id",))
    original_candidates = load(ROOT / "data/frozen_manifest.json")["models"]
    extension_candidates = load(ROOT / "data/revision_v2/candidates.json")["models"]
    candidates = {m["id"]: m for m in original_candidates + extension_candidates}
    check(len(candidates) == len(original_candidates) + len(extension_candidates), "Duplicate screened candidate")
    check(set(coverage) == {(model,) for model in candidates}, "Screened roster omits or adds a candidate")
    check(len(candidates) == summary["screened_candidates"], "Screened-candidate total mismatch")
    for model, info in model_info.items():
        row = coverage[(model,)]
        check(row["included"] == str(model in eligible), "Incorrect coverage decision")
        check(row["api_id"] == info["model"] and row["provider_tag"] == info["provider_tag"], "Incorrect roster metadata")
        for trait in TRAITS:
            check(int(row[trait]) == expected_profiles[(model, trait)]["n"], "Incorrect exclusion-domain count")
    for model_id in set(candidates) - set(model_info):
        row = coverage[(model_id,)]
        check(row["included"] == "False" and int(row["main_attempts"]) == 0, "Setup-only model included in main data")
        check(all(int(row[t]) == 0 for t in TRAITS), "Setup-only model has invented domain scores")
        candidate = candidates[model_id]
        setup_name = "setup-" + model_id + "-" + payload_hash(candidate["payload"])[:10]
        setup = load(ROOT / "data/revision_v2/runs" / (setup_name + ".json"))
        terminal = load(ROOT / "data/revision_v2/attempts" / (setup["terminal_attempt_id"] + ".json"))
        check(terminal["response"]["status"] != 200 or terminal["response"]["data"].get("error"), "Setup-only exclusion lacks a failed final setup record")
    excluded = indexed(csv_rows(derived / "excluded_models.csv"), ("model_id",))
    check(excluded == {key: row for key, row in coverage.items() if row["included"] == "False"}, "Exclusion CSV differs from independently checked coverage")
    check((EXPORTS / "excluded_models.csv").read_bytes() == (derived / "excluded_models.csv").read_bytes(), "Archived exclusion CSV is stale")
    sensitivity = {str(n): sum(all(expected_profiles[(model, t)]["n"] >= n for t in TRAITS) for model in model_info) for n in (2, 5, 8, 10)}
    check(sensitivity == summary["coverage_threshold_sensitivity"], "Threshold sensitivity mismatch")
    check(numeric == summary["numeric_ratings"] and nulls == summary["explicit_nulls"], "Item totals mismatch")
    check(strict_count == summary["strict_valid_responses"] and len(recoveries) == summary["format_recovered_responses"], "Strict/recovered response totals mismatch")
    check(dict(status) == summary["statuses"] and score_count == summary["all_domain_administration_scores"], "Outcome totals mismatch")
    # Resolve historic setup and main prices by request hash, including amended
    # candidates. A current price cannot stand in for a dated setup price.
    configurations = {}
    for folder in (ROOT / "data", ROOT / "data/revision_v2"):
        paths = [folder / "frozen_manifest.json", folder / "candidates.json"] + list((folder / "candidate_history").glob("*.json"))
        for path in paths:
            if path.exists():
                for model in load(path)["models"]:
                    key = payload_hash(model["payload"])
                    if key in configurations:
                        check(configurations[key]["price_per_token"] == model["price_per_token"], "Ambiguous historical price")
                    configurations[key] = model
    # Independently sum receipts and retained reservations with decimal arithmetic.
    money = {service: {"reported": Decimal(0), "budget": Decimal(0), "estimated": Decimal(0), "attempts": 0}
             for service in ("openrouter", "groq", "cohere")}
    for attempt in attempts_all:
        bucket = money[attempt["service"]]
        body = attempt.get("response", {}).get("data", {})
        config = configurations[attempt["request_sha256"]]
        price = {key: Decimal(str(value)) for key, value in config["price_per_token"].items()}
        usage = body.get("usage") or {}
        if attempt["service"] == "cohere":
            token_record = usage.get("billed_units") or {}
            raw_input, raw_output = token_record.get("input_tokens"), token_record.get("output_tokens")
        else:
            raw_input, raw_output = usage.get("prompt_tokens"), usage.get("completion_tokens")
        check(raw_input == attempt.get("input_tokens") and raw_output == attempt.get("output_tokens"), "Stored token usage differs from receipt")
        estimate = None if raw_input is None or raw_output is None else Decimal(str(raw_input)) * price["prompt"] + Decimal(str(raw_output)) * price["completion"]
        if estimate is None:
            check(attempt.get("catalog_estimated_cost_usd") is None, "Cost estimate lacks token evidence")
        else:
            check(abs(Decimal(str(attempt["catalog_estimated_cost_usd"])) - estimate) < Decimal("1e-12"), "Token-price calculation mismatch")
        raw_cost = (body.get("usage") or {}).get("cost") if attempt["service"] == "openrouter" else None
        check(raw_cost == attempt.get("reported_cost_usd"), "Stored cost differs from raw receipt")
        if raw_cost is not None:
            check(Decimal(str(raw_cost)).is_finite() and Decimal(str(raw_cost)) >= 0, "Invalid receipt cost")
            bucket["reported"] += Decimal(str(raw_cost))
        reserved = Decimal(str(attempt["reserved_usd"]))
        payload = attempt["request"]
        prompt_bound = sum(len(message["content"].encode()) for message in payload["messages"]) + 512
        max_tokens = payload.get("max_tokens", payload.get("max_completion_tokens"))
        expected_reserve = Decimal("1.05") * (prompt_bound * price["prompt"] + max_tokens * price["completion"])
        check(abs(reserved - expected_reserve) < Decimal("1e-12"), "Reservation calculation mismatch")
        budget = Decimal(str(attempt.get("budget_usd", attempt["reserved_usd"])))
        expected_budget = Decimal(str(raw_cost)) if raw_cost is not None else (estimate if estimate is not None else reserved)
        check(abs(budget - expected_budget) < Decimal("1e-12"), "Ledger does not follow cost/estimate/reservation rule")
        check(0 <= budget <= reserved + Decimal("0.000000000001"), "Per-request budget exceeds reservation")
        bucket["budget"] += budget
        bucket["estimated"] += Decimal(str(attempt.get("catalog_estimated_cost_usd") or 0))
        bucket["attempts"] += 1
    for cost in summary["costs"]:
        bucket = money[cost["service"]]
        check(bucket["attempts"] == cost["attempts"], "Cost attempt count mismatch")
        for field, expected in (("reported_usd", bucket["reported"]), ("conservative_ledger_usd", bucket["budget"]), ("catalog_estimated_usd", bucket["estimated"])):
            check(abs(Decimal(str(cost[field])) - expected) < Decimal("1e-12"), "Cost total mismatch")
    total_budget = sum(bucket["budget"] for bucket in money.values())
    check(total_budget <= Decimal("0.48"), "Cumulative budget exceeds cap")
    account = load(derived / "account_reconciliation.json")
    check(Decimal(str(account["usage_usd"])) + Decimal(str(account["remaining_key_allowance_usd"])) == Decimal("0.5"), "Account allowance arithmetic mismatch")
    check(abs(Decimal(str(account["captured_response_costs_usd"])) - money["openrouter"]["reported"]) < Decimal("1e-12"), "Account receipt reconciliation mismatch")
    setup_count = sum(run["stage"] == "setup" for _, run in units_all)
    check(len(attempts_all) == summary["http_attempts"] and setup_count == summary["setup_administrations"], "Setup/retry totals mismatch")
    differences = {}
    for trait in TRAITS:
        values = {model: expected_profiles[(model, trait)]["mean"] for model in eligible}
        low, high = min(values.values()), max(values.values())
        check(math.isclose(float(high - low), summary["trait_ranges_in_comparison"][trait]["range"], abs_tol=1e-12), "Domain range mismatch")
        differences[trait] = {"minimum": float(low), "maximum": float(high), "range": float(high - low)}
    save(OUT / "recovered_response_trace.json", recoveries)
    check(len({m["model"] for m in model_info.values()}) == len(model_info), "Repeated API model identifiers")
    check(len(model_info) == summary["models_with_main_data"], "Main-tested model count mismatch")
    check(len({m["developer"] for m in model_info.values()}) == summary["tested_developers"], "Tested-developer count mismatch")
    check(len({model_info[m]["developer"] for m in eligible}) == summary["included_developers"], "Retained-developer count mismatch")
    report = {"checked_at": utc(), "official_items_and_keys_verified": 50, "independent_reader_disagreements": 0,
              "main_attempt_slots": len(admin_csv), "setup_slots": setup_count, "http_attempt_records": len(attempts_all),
              "unique_returned_generation_ids": len(ids), "frozen_file_hash_checks": frozen_checks,
              "numeric_items_verified": numeric, "null_items_verified": nulls,
              "independent_domain_scores": score_count, "all_profile_cells": len(all_profiles),
              "printed_comparison_cells": len(comparison), "comparison_models": len(eligible),
              "missing_comparison_cells": 0, "recovered_maps_independently_read": len(recoveries),
              "strict_maps_independently_read": strict_count,
              "sensitivity": sensitivity, "trait_ranges": differences,
              "costs": {service: {field: str(value) if isinstance(value, Decimal) else value for field, value in totals.items()} for service, totals in money.items()},
              "cumulative_budget_usd": str(total_budget), "all_checks_passed": True,
              "limits": ["This is a computational consistency audit, not independent human peer review.",
                         "Direct Groq/Cohere invoices and hidden provider behavior are not verified."]}
    if args.pdf:
        report["pdf"] = audit_pdf(table_rows)
    save(OUT / "report.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
