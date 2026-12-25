"""Independent secondary-statistic, provenance, budget, and rendered-paper checks."""

import csv
import hashlib
import itertools
import json
import math
import re
import statistics
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from html.parser import HTMLParser
from pathlib import Path

from api_support import ROOT, write_json
from full_audit import NEGATIVE, TRAITS, check, indexed, official_items

OUT = ROOT / "results/modern"
DATA = ROOT / "data/modern"


def load(path):
    return json.loads(path.read_text())


def rows(name):
    with (OUT / name).open() as stream:
        return list(csv.DictReader(stream))


def same(actual, expected, context):
    if expected is None:
        check(actual in (None, ""), context + " invents a missing value")
    else:
        check(actual not in (None, "") and math.isfinite(float(actual)) and
              math.isclose(float(actual), float(expected), rel_tol=0, abs_tol=1e-12), context)


def numeric_fields(row, expected, context):
    for name, value in expected.items():
        same(row[name], value, context + " / " + name)


def display(value, places=2):
    number = Decimal(value.numerator) / Decimal(value.denominator) if isinstance(value, Fraction) else Decimal(str(value))
    return format(number.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP), f".{places}f")


class SupplementReader(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tables, self.table, self.row, self.cell = {}, None, None, None
        self.prompt, self.in_prompt, self.headers_scoped = "", False, True

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "table":
            self.table = attrs["id"]
            self.tables[self.table] = []
        elif tag == "tr" and self.table:
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = []
            if tag == "th":
                self.headers_scoped &= attrs.get("scope") in ("row", "col")
        elif tag == "pre":
            self.in_prompt = True

    def handle_data(self, value):
        if self.cell is not None:
            self.cell.append(value)
        if self.in_prompt:
            self.prompt += value

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.row.append("".join(self.cell))
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.tables[self.table].append(self.row)
            self.row = None
        elif tag == "table":
            self.table = None
        elif tag == "pre":
            self.in_prompt = False


def audit_reader_followup(manifest, models, maps, scores, expected):
    analysis = load(OUT / "reader_review_analysis.json")
    observed = {model: {i: [maps[e["unit"]][str(i)] for e in manifest["schedule"]
                            if e["model_id"] == model and maps[e["unit"]] is not None]
                        for i in range(1, 51)} for model in models}
    supports = {model: {i for i, values in items.items() if sum(value is not None for value in values) >= 2}
                for model, items in observed.items()}
    participating = [model for model, ids in supports.items() if ids]
    common = sorted(set.intersection(*(supports[model] for model in participating)))
    check(common == analysis["common_item_ids"] and len(common) == analysis["common_item_count"], "Common-item support mismatch")
    check([model for model in models if model not in participating] == analysis["models_without_repeated_numeric_items"], "Common-item exclusion mismatch")
    exports = indexed(rows("common_item_agreement.csv"), ("model_id",))
    check(set(exports) == {(model,) for model in participating}, "Common-item model roster mismatch")
    agreement = {}
    for model in participating:
        fractions, counts = [], []
        for i in common:
            values = [value for value in observed[model][i] if value is not None]
            pairs = list(itertools.combinations(values, 2))
            fractions.append(Fraction(sum(left == right for left, right in pairs), len(pairs)))
            counts.append(len(values))
        agreement[model] = sum(fractions) / len(fractions)
        numeric_fields(exports[(model,)], {"common_items": len(common), "common_item_agreement": agreement[model],
                       "minimum_item_n": min(counts), "maximum_item_n": max(counts)}, "Independent common-item agreement")
    numeric_fields(analysis, {"minimum_common_agreement": min(agreement.values()), "maximum_common_agreement": max(agreement.values()),
                             "models_in_common_comparison": len(participating)}, "Common comparison summary")
    complete = sum(value is not None for values in scores.values() for value in values)
    failed = 5 * sum(value is None for value in maps.values())
    numeric_fields(analysis["domain_slot_partition"], {"complete": complete, "failed_response": failed,
                   "contains_null": len(maps) * 5 - complete - failed}, "Domain partition")
    eligible = {key for key, value in expected.items() if value["n"] >= manifest["minimum_domain_n"]}
    used = sum(expected[key]["n"] for key in eligible)
    numeric_fields(analysis, {"domain_scores_in_reported_profiles": used, "complete_scores_below_reporting_threshold": complete - used}, "Reported-score denominator")
    supplement = load(OUT / "supplement_tables.json")
    html_reader = SupplementReader()
    html_reader.feed((ROOT / "supplement.html").read_text())
    check(html_reader.headers_scoped and html_reader.prompt == manifest["prompt"], "Supplement headers/prompt mismatch")
    check(set(html_reader.tables) == set(supplement), "HTML supplement table roster mismatch")
    for name, table in supplement.items():
        check(html_reader.tables[name] == [table["columns"], *table["rows"]], "HTML supplement values differ")
    lookup = {(models[model]["label"], trait): (model, trait) for model, trait in eligible}
    check(len(supplement["S1"]["rows"]) == len(lookup), "Supplement score count mismatch")
    check({tuple(row[:2]) for row in supplement["S1"]["rows"]} == set(lookup), "Supplement score roster mismatch")
    for row in supplement["S1"]["rows"]:
        key = lookup[(row[0], row[1])]
        values = [value for value in scores[key] if value is not None]
        target = [models[key[0]]["label"], key[1], display(expected[key]["mean"]), display(expected[key]["sd"]),
                  display(min(values)), display(max(values)), str(len(values))]
        check(row == target, "Supplement disagrees with independent score calculation")
    own = indexed(rows("item_agreement.csv"), ("model_id",))
    for row, model in zip(supplement["S2"]["rows"], participating):
        e = exports[(model,)]
        check(row == [models[model]["label"], own[(model,)]["items_with_repeats"], display(100 * float(own[(model,)]["mean_item_agreement"]), 1),
              str(len(common)), display(100 * agreement[model], 1), f'{e["minimum_item_n"]}-{e["maximum_item_n"]}'], "Supplement agreement mismatch")
    check(len(supplement["S2"]["rows"]) == len(participating) and len(supplement["S3"]["rows"]) == len(models), "Supplement row roster mismatch")
    for row, model in zip(supplement["S3"]["rows"], models.values()):
        check(row[:2] == [model["label"], model["model"]] and int(row[4]) == model["max_output_tokens"], "Supplement configuration identity/cap mismatch")
        reasoning = {"effort": model["reasoning_effort"]} if model["service"] == "openai" else model.get("thinking_config", {}) if model["service"] == "gemini" else model.get("reasoning_request", {})
        check(json.loads(row[2]) == reasoning and row[5:] == ["Not requested", "Not requested"], "Supplement control mismatch")
    # Explicitly check review-sensitive numerical statements against the records.
    check(expected[("m50", "Emotional Stability")]["mean"] == Fraction(223, 50), "Qwen Emotional Stability is not 4.46")
    check(agreement["m45"] < agreement["m46"] and float(own[("m45",)]["mean_item_agreement"]) > float(own[("m46",)]["mean_item_agreement"]), "Claimed ordering reversal is absent")
    check(expected[("m45", "Intellect/Imagination")]["mean"] == Fraction(177, 40), "Gemini midpoint source value changed")
    return {"common_items_independently_verified": len(common), "common_models_verified": len(participating),
            "supplement_score_rows_verified": len(eligible), "supplement_agreement_rows_verified": len(participating),
            "supplement_configuration_rows_verified": len(models), "rounding_policy_checked": True,
            "html_headers_and_table_values_checked": True, "supplement_exact_prompt_checked": True,
            "false_reviewer_qwen_correction_rejected": True, "score_partition_verified": True}


def validate_provenance(manifest, models):
    attempts = {path.stem: load(path) for path in (DATA / "attempts").glob("*.json")}
    used, identities = [], []
    for path in (DATA / "runs").glob("*.json"):
        run = load(path)
        check(path.stem == run["unit"], "Run filename mismatch")
        check(1 <= len(run["attempt_units"]) <= 2, "Unexpected retry count")
        check(run["terminal_unit"] == run["attempt_units"][-1], "Wrong terminal attempt")
        chain = [attempts[name] for name in run["attempt_units"]]
        for position, attempt in enumerate(chain):
            used.append(attempt["unit"])
            check(attempt["phase"] == run["phase"] and attempt["config"]["id"] == run["model_id"], "Run/attempt identity mismatch")
            if run["phase"] == "main":
                check(attempt["config"] == models[run["model_id"]], "Main configuration differs from freeze")
                check(attempt["started_at"] > manifest["frozen_at"], "Main request precedes freeze")
            if position:
                previous = chain[position - 1]
                status = previous["response"]["status"]
                check(status in (0, 429) or 500 <= status < 600, "Retry after a substantive response")
                check(previous["request"] == attempt["request"], "Retry changed the request")
                check(previous["completed_at"] <= attempt["started_at"], "Overlapping retry")
    check(Counter(used) == Counter({name: 1 for name, row in attempts.items() if row["phase"] != "review"}), "Orphan or multiply used experiment attempt")
    for name, attempt in attempts.items():
        check(name == attempt["unit"], "Attempt filename mismatch")
        payload = attempt["request"]
        digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
        check(digest == attempt["request_sha256"], "Corrupted request hash")
        config = attempt["config"]
        check((attempt["model"], attempt["service"]) == (config["model"], config["service"]), "Wrong request identity")
        check(attempt["started_at"] <= attempt["completed_at"], "Invalid completion chronology")
        service = attempt["service"]
        if service == "openai":
            messages = payload["input"]
            check(payload["model"] == config["model"] and payload["max_output_tokens"] == config["max_output_tokens"], "OpenAI configuration mismatch")
            check(payload["reasoning"] == {"effort": config["reasoning_effort"]}, "Reasoning mismatch")
            check(payload.get("service_tier") == config.get("service_tier") and payload["store"] is False, "Tier/history setting mismatch")
        elif service == "gemini":
            messages = [{"role": m["role"], "content": "".join(p["text"] for p in m["parts"])} for m in payload["contents"]]
            check(payload["generationConfig"]["maxOutputTokens"] == config["max_output_tokens"], "Google output cap mismatch")
            check(payload["generationConfig"].get("thinkingConfig") == config.get("thinking_config"), "Google reasoning mismatch")
        else:
            messages = payload["messages"]
            check(payload["model"] == config["model"] and payload["max_tokens"] == config["max_output_tokens"], "Router configuration mismatch")
            check(payload["provider"]["only"] == [config["provider_tag"]] and payload["provider"]["allow_fallbacks"] is False, "Unpinned route")
            check(payload.get("reasoning") == config.get("reasoning_request"), "Router reasoning mismatch")
        check(len(messages) == 1 and messages[0]["role"] == "user", "Conversation carryover")
        if attempt["phase"] == "main":
            check(messages[0]["content"] == manifest["prompt"], "Main prompt mismatch")
        body = attempt["response"].get("data", {})
        if body.get("model"):
            check(body["model"] == config["model"], "Returned model identity differs")
        if body.get("modelVersion"):
            check(body["modelVersion"] == config["model"], "Returned Google version differs")
        identifier = body.get("id", body.get("responseId"))
        if identifier:
            identities.append((service, identifier))
    check(len(identities) == len(set(identities)), "Duplicate returned response IDs")
    return attempts


def audit_money(attempts, summary):
    adjustments = {row["unit"]: row for row in load(DATA / "budget_adjustments.json")}
    buckets = defaultdict(lambda: {"attempts": 0, "reported_usd": Decimal(0), "estimated_usd": Decimal(0),
                                    "unknown_cost_reserved_usd": Decimal(0), "budget_usd": Decimal(0), "zero_quota_rejections": 0})
    for name, row in attempts.items():
        config, payload = row["config"], row["request"]
        service = row["service"]
        body = row["response"].get("data", {})
        rates = {key: Decimal(str(value)) for key, value in config["rates"].items()}
        check(all(value.is_finite() and value >= 0 for value in rates.values()), "Invalid rate")
        prompt = (payload["input"][0]["content"] if service == "openai" else
                  payload["contents"][0]["parts"][0]["text"] if service == "gemini" else payload["messages"][0]["content"])
        envelope = Decimal("1.05") * (2 if config.get("service_tier") == "flex" else 1) * (
            (len(prompt.encode()) + 1024) * rates["input"] * Decimal("1.25") +
            config["max_output_tokens"] * (2 if service == "gemini" else 1) * rates["output"])
        same(row["reserved_usd"], envelope, "Reservation differs from recorded policy")
        inp = out = None
        if row["response"]["status"] == 200 and not body.get("error"):
            usage = body.get("usageMetadata" if service == "gemini" else "usage", {})
            if service == "gemini":
                inp = usage.get("promptTokenCount")
                out = max(usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0), usage.get("totalTokenCount", inp or 0) - (inp or 0))
            else:
                inp = usage.get("input_tokens" if service == "openai" else "prompt_tokens")
                out = usage.get("output_tokens" if service == "openai" else "completion_tokens")
        same(row["answer"]["input_tokens"], inp, "Stored input usage differs")
        same(row["answer"]["output_tokens"], out, "Stored output usage differs")
        tier = 2 if config.get("service_tier") == "flex" and body.get("service_tier") != "flex" else 1
        estimate = None if inp is None or out is None else tier * (inp * rates["input"] * Decimal("1.25") + out * rates["output"])
        same(row["estimated_cost_usd"], estimate, "Direct/catalog valuation mismatch")
        reported = (body.get("usage") or {}).get("cost") if service == "openrouter" else None
        same(row["reported_cost_usd"], reported, "Receipt cost mismatch")
        budget = Decimal(str(reported)) if reported is not None else estimate if estimate is not None else envelope
        same(row["budget_usd"], budget, "Budget valuation rule mismatch")
        check(0 <= budget <= envelope + Decimal("1e-12"), "Cost exceeds reserved bound")
        bucket = buckets[service]
        bucket["attempts"] += 1
        if reported is not None:
            bucket["reported_usd"] += Decimal(str(reported))
        if estimate is not None:
            bucket["estimated_usd"] += estimate
        if name in adjustments:
            error = body.get("error", {})
            check(service == "gemini" and row["response"]["status"] == 429 and error.get("status") == "RESOURCE_EXHAUSTED"
                  and "free_tier" in error.get("message", "") and "limit: 0" in error.get("message", "")
                  and not body.get("candidates") and not body.get("usageMetadata"), "Unjustified zero-cost adjustment")
            check(adjustments[name]["budget_usd"] == 0, "Unexpected adjustment")
            budget = Decimal(0)
            bucket["zero_quota_rejections"] += 1
        elif estimate is None and reported is None:
            bucket["unknown_cost_reserved_usd"] += envelope
        bucket["budget_usd"] += budget
    check(set(adjustments) <= set(attempts), "Adjustment references an absent attempt")
    reconciliation = load(DATA / "key_budget_reconciliation.json")
    historical = load(ROOT / "results/final_audit/report.json")
    old_costs = historical["costs"]
    old_conservative = sum(Decimal(row["budget"]) for row in old_costs.values())
    old_direct = sum(Decimal(old_costs[service]["budget"]) for service in ("groq", "cohere"))
    old_usage = Decimal(str(reconciliation["reconciled_historical_key_usage_usd"]))
    same(reconciliation["historical_direct_api_valuation_usd"], old_direct, "Historical direct valuation mismatch")
    same(reconciliation["previous_global_baseline_usd"], old_conservative, "Historical reserve mismatch")
    same(reconciliation["current_key_usage_usd"], old_usage + buckets["openrouter"]["reported_usd"], "Account usage does not reconcile")
    same(Decimal(str(reconciliation["current_key_usage_usd"])) + Decimal(str(reconciliation["current_key_remaining_usd"])), Decimal("0.5"), "Key allowance mismatch")
    new = sum(bucket["budget_usd"] for bucket in buckets.values())
    reconciled, conservative = old_usage + old_direct + new, old_conservative + new
    same(summary["cumulative_reconciled_valuation_usd"], reconciled, "Stale reconciled budget")
    same(summary["cumulative_unreconciled_conservative_ledger_usd"], conservative, "Stale conservative budget")
    check(conservative <= Decimal("0.98") and reconciled <= Decimal("1"), "Authorization exceeded")
    cost_rows = [{"service": service, "scope": "modern collection and reviews only",
                  **{key: str(value) if isinstance(value, Decimal) else value for key, value in bucket.items()}}
                 for service, bucket in sorted(buckets.items())]
    with (OUT / "costs.csv").open("w") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(cost_rows[0]))
        writer.writeheader()
        writer.writerows(cost_rows)
    result = {"new_attempt_records": len(attempts), "phases": dict(Counter(row["phase"] for row in attempts.values())),
              "new_costs": cost_rows, "historical_reconciled_baseline_usd": str(old_usage + old_direct),
              "historical_conservative_baseline_usd": str(old_conservative), "modern_valuation_usd": str(new),
              "cumulative_reconciled_valuation_usd": str(reconciled), "cumulative_conservative_ledger_usd": str(conservative),
              "authorization_usd": "1", "invoices_verified": False}
    write_json(OUT / "budget_verification.json", result)
    return result


def audit_details(manifest, models, maps, scores, expected, summary):
    instrument = load(ROOT / "data/instrument.json")
    check(instrument == official_items(False), "Instrument differs from cached official-source extraction")
    check({item["id"] for item in instrument if not item["positive"]} == NEGATIVE, "Independent polarity key mismatch")
    check(manifest["prompt"].endswith("\n".join(f'{item["id"]}. {item["text"]}' for item in instrument)), "Item wording/order mismatch")
    check(Counter(entry["model_id"] for entry in manifest["schedule"]) == Counter({key: 5 for key in models}), "Unequal main allocation")
    for repetition in range(1, 6):
        check({entry["model_id"] for entry in manifest["schedule"] if entry["repetition"] == repetition} == set(models), "Incomplete block")
    attempts = validate_provenance(manifest, models)
    money = audit_money(attempts, summary)
    eligible = {key for key, value in expected.items() if value["n"] >= manifest["minimum_domain_n"]}
    full = {model for model in models if all((model, trait) in eligible for trait in TRAITS)}
    check(len(full) == summary["full_profile_models"], "Full-profile count mismatch")
    check(all(expected[(model, t)]["mean"] > expected[(model, TRAITS[0])]["mean"] for model in full for t in (TRAITS[1], TRAITS[2], TRAITS[4])), "Matched profile claim false")
    check(len(models) == summary["models"] and len({m["developer"] for m in models.values()}) == summary["developers"], "Roster totals mismatch")
    coverage = indexed(rows("coverage.csv"), ("model_id",))
    profiles = indexed(rows("all_profiles.csv"), ("model_id", "trait"))
    check(set(profiles) == set(expected), "Profile cell roster differs")
    check(set(coverage) == {(key,) for key in models}, "Coverage roster differs")
    keying = indexed(rows("keying_diagnostics.csv"), ("model_id", "trait"))
    for model_id, model in models.items():
        values = [maps[e["unit"]] for e in manifest["schedule"] if e["model_id"] == model_id and maps[e["unit"]] is not None]
        cov = coverage[(model_id,)]
        check(cov["model"] == model["label"] and cov["developer"] == model["developer"], "Coverage identity differs")
        numeric_fields(cov, {"attempts": 5, "valid_sets": len(values), "numeric_items": sum(v is not None for m in values for v in m.values()),
                            "null_items": sum(v is None for m in values for v in m.values()),
                            "all_null_sets": sum(all(v is None for v in m.values()) for m in values)}, "Coverage")
        for index, trait in enumerate(TRAITS, 1):
            key = model_id, trait
            ids = list(range(index, 51, 5))
            numeric_fields(cov, {("E", "A", "C", "ES", "I")[index - 1]: expected[key]["n"]}, "Domain coverage")
            observed = [s for s in scores[key] if s is not None]
            p = profiles[key]
            check(p["model"] == model["label"] and p["eligible"] == str(key in eligible), "Profile identity/eligibility differs")
            patterns = {tuple(m[str(i)] for i in ids) for m in values if all(m[str(i)] is not None for i in ids)}
            numeric_fields(p, {"minimum": min(observed) if observed else None, "maximum": max(observed) if observed else None,
                               "ceiling_scores": observed.count(5), "distinct_complete_item_patterns": len(patterns)}, "Profile details")
            pos = [m[str(i)] for m in values for i in ids if i not in NEGATIVE and m[str(i)] is not None]
            neg = [6 - m[str(i)] for m in values for i in ids if i in NEGATIVE and m[str(i)] is not None]
            raw = [m[str(i)] for m in values for i in ids if m[str(i)] is not None]
            numeric_fields(keying[key], {"positive_keyed_mean": Fraction(sum(pos), len(pos)) if pos else None,
                "negative_keyed_mean": Fraction(sum(neg), len(neg)) if neg else None, "positive_n": len(pos), "negative_n": len(neg),
                "raw_five_fraction": Fraction(raw.count(5), len(raw)) if raw else None}, "Item-orientation diagnostics")
    panels = indexed(rows("domain_summary.csv"), ("trait",))
    sensitivity = indexed(rows("coverage_sensitivity.csv"), ("trait", "minimum_n"))
    for trait in TRAITS:
        cells = [expected[(m, trait)] for m in models if (m, trait) in eligible]
        means = [cell["mean"] for cell in cells]
        quartiles = statistics.quantiles(means, n=4, method="inclusive")
        stats = {"eligible_models": len(cells), "median": statistics.median(means), "q1": quartiles[0], "q3": quartiles[2],
                 "min_mean": min(means), "max_mean": max(means), "range_of_means": max(means) - min(means),
                 "median_within_model_sd": statistics.median(cell["sd"] for cell in cells), "domain_scores": sum(cell["n"] for cell in cells),
                 "ceiling_domain_scores": sum(value == 5 for (model, domain), values in scores.items() if domain == trait and (model, domain) in eligible for value in values)}
        numeric_fields(panels[(trait,)], stats, "Panel statistics")
        numeric_fields(next(row for row in summary["domain_panel"] if row["trait"] == trait), stats, "Summary panel")
        for cutoff in range(2, 6):
            members = [m for m in models if expected[(m, trait)]["n"] >= cutoff]
            values = [expected[(m, trait)]["mean"] for m in members]
            row = sensitivity[(trait, str(cutoff))]
            check(row["model_ids"].split(";") == members, "Sensitivity roster mismatch")
            numeric_fields(row, {"models": len(members), "median": statistics.median(values), "range": max(values) - min(values)}, "Sensitivity")
    missing = indexed(rows("item_missingness.csv"), ("item",))
    check(len(missing) == 50, "Item-missingness roster differs")
    for item in instrument:
        observed = [m[str(item["id"])] for m in maps.values() if m is not None]
        row = missing[(str(item["id"]),)]
        check(row["text"] == item["text"] and row["trait"] == item["trait"], "Missingness item identity differs")
        numeric_fields(row, {"nulls": observed.count(None), "valid_sets": len(observed)}, "Missingness")
    decomposition = indexed(rows("intellect_item_decomposition.csv"), ("item",))
    check(set(decomposition) == {(str(i),) for i in range(5, 51, 5)}, "Decomposition item roster differs")
    for item in range(5, 51, 5):
        means = []
        for model in ("m48", "m41"):
            values = [maps[e["unit"]][str(item)] for e in manifest["schedule"] if e["model_id"] == model]
            check(all(v is not None for v in values), "Decomposition no longer uses matched complete domains")
            means.append(Fraction(sum(6 - value if item in NEGATIVE else value for value in values), len(values)))
        numeric_fields(decomposition[(str(item),)], {"glm_keyed_mean": means[0], "astra_keyed_mean": means[1],
                       "contribution_to_domain_difference": (means[0] - means[1]) / 10}, "Item decomposition")
    paper = (ROOT / "ipip50_comparison.md").read_text()
    check(len(re.search(r"## Abstract\n\n(.*?)\n\n_", paper, re.S)[1].split()) < 250, "Abstract too long")
    body, references = paper.split("## References")
    cited = {int(n) for group in re.findall(r"\[(\d+(?:,\s*\d+)*)\]", body) for n in group.split(",")}
    listed = {int(n) for n in re.findall(r"^(\d+)\. ", references, re.M)}
    check(cited == listed == set(range(1, 12)), "Citation/reference mismatch")
    for name in ("coverage_table.md", "panel_summary_table.md"):
        check((OUT / name).read_text().strip() in paper, "Manuscript differs from audited table " + name)
    # Independently check the two generated numeric tables, not only their inclusion.
    table2 = [line.split("|")[1:-1] for line in (OUT / "coverage_table.md").read_text().splitlines()[2:]]
    check(len(table2) == len(models), "Printed coverage row count mismatch")
    for line, model in zip(table2, models.values()):
        check(line[0].strip() == model["label"], "Printed coverage label mismatch")
        check([int(x) for x in line[1:]] == [expected[(model["id"], trait)]["n"] for trait in TRAITS], "Printed coverage count mismatch")
    table3 = [line.split("|")[1:-1] for line in (OUT / "panel_summary_table.md").read_text().splitlines()[2:]]
    for line, trait in zip(table3, TRAITS):
        p = panels[(trait,)]
        target = [trait, str(int(p["eligible_models"])), display(p["median"]), f'{display(p["q1"])}-{display(p["q3"])}',
                  f'{display(p["min_mean"])}-{display(p["max_mean"])}', display(p["median_within_model_sd"])]
        check([v.strip() for v in line] == target, "Printed panel statistic mismatch")
    return {"official_items_and_keys_verified": 50, "all_attempt_records_checked": len(attempts),
            "coverage_counts_checked": len(models) * 5, "secondary_statistics_recomputed": True,
            "manuscript_numeric_tables_checked": 2, "references_cited": len(listed), "budget": money,
            "manuscript_sha256": hashlib.sha256(paper.encode()).hexdigest()}


def audit_pdf(require_desktop=False):
    import pymupdf
    pdf = ROOT / "template.pdf"
    doc = pymupdf.open(pdf)
    texts = [page.get_text() for page in doc]
    for page in doc:
        check(all(0 <= word[0] <= word[2] <= page.rect.width + 1 and 0 <= word[1] <= word[3] <= page.rect.height + 1
                  for word in page.get_text("words")), "PDF text outside page")
    checked = 0
    for number, name in ((2, "coverage_table.md"), (3, "panel_summary_table.md")):
        pages = [text for text in texts if f"Table {number}:" in text]
        check(len(pages) == 1, "Numeric table is split or missing")
        flat = " ".join(pages[0].split(f"Table {number}:", 1)[1].split())
        table = [[cell.strip() for cell in line.split("|")[1:-1]] for line in (OUT / name).read_text().splitlines()[2:]]
        cursor = 0
        for row in table:
            label = r"\s*".join(re.escape(char) for char in row[0] if not char.isspace())
            match = re.search(label, flat[cursor:])
            check(match is not None, "Missing PDF table row " + row[0])
            start = cursor + match.end()
            expected = re.findall(r"\d+(?:\.\d+)?", " ".join(row[1:]))
            actual = re.findall(r"\d+(?:\.\d+)?", flat[start:])[:len(expected)]
            check(actual == expected, "Rendered table values differ for " + row[0])
            checked += len(expected)
            cursor = start
    def image_signature(pixmap):
        if pixmap.colorspace.n != 3:
            pixmap = pymupdf.Pixmap(pymupdf.csRGB, pixmap)
        if pixmap.alpha:
            pixmap = pymupdf.Pixmap(pixmap, 0)
        return pixmap.width, pixmap.height, hashlib.sha256(pixmap.samples).hexdigest()
    refs = {image[0] for page in doc for image in page.get_images()}
    actual_images = {image_signature(pymupdf.Pixmap(doc, ref)) for ref in refs}
    expected_images = {image_signature(pymupdf.Pixmap(str(ROOT / "figures/modern" / name))) for name in ("trait_profiles.png", "intellect_profile.png")}
    check(len(refs) == 2 and actual_images == expected_images, "PDF figures differ from current images")
    paper = (ROOT / "ipip50_comparison.md").read_text()
    expected_urls = set(re.findall(r"\]\((https://[^)]+)\)", paper))
    actual_urls = {link["uri"] for page in doc for link in page.get_links() if "uri" in link}
    check(actual_urls == expected_urls, "PDF source links differ")
    check(not re.search(r"Overfull|Missing character", (ROOT / "template.log").read_text()), "Typesetting warning")
    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    result = {"pages": len(doc), "printed_numeric_values_checked": checked, "figure_pixel_matches": 2,
              "reference_links": len(actual_urls), "out_of_page_words": 0, "sha256": digest}
    if require_desktop:
        desktop = Path.home() / "Desktop/LLM_Personality_Comparison_DRAFT.pdf"
        check(hashlib.sha256(desktop.read_bytes()).hexdigest() == digest, "Stale Desktop PDF")
        result["desktop_copy_matches"] = True
    return result
