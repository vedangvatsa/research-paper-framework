#!/usr/bin/env python3
"""Generate all-study text tables and semantic HTML without model calls."""

import html
import json
import subprocess

from api_support import ROOT, write_json
from overall_details import OUT, rows
from generate_supplement import CSS, table
from release_version import RELEASE_VERSION
from reporting import rounded


def main():
    summary = json.loads((OUT / "summary.json").read_text())
    details = json.loads((OUT / "details.json").read_text())
    prompt = json.loads((ROOT / "data/modern/frozen_manifest.json").read_text())["prompt"]
    manuscript = (ROOT / "ipip50_comparison.md").read_text()
    paper_title = manuscript.splitlines()[0].removeprefix("# ")
    title = paper_title + " Supplementary Materials"
    explanation = (f"Companion release {RELEASE_VERSION}. This completed comparison includes 55 tested configurations and 460 main questionnaire attempts. "
                   "Eligibility requires at least three complete domain scores and at least half the planned attempts, giving thresholds of 5/10, 3/5, or 3/3. "
                   "A score requires ten numeric item answers. Reported means use the available complete-domain scores; incomplete domains are excluded. Non-applicable items are not replaced with neutral ratings. "
                   "All means use unrounded observations; displayed values use decimal half-up rounding. Ranges are observed minima/maxima, not confidence intervals.")
    page = [f"<h1>{title}</h1><p>{explanation}</p>"]
    md = ["# " + title, explanation]
    profiles = rows("reported_profiles.csv")
    score_rows = [[r["model"], r["trait"], rounded(r["mean"]), rounded(r["sd"]), rounded(r["minimum"]), rounded(r["maximum"]), f'{r["n"]}/{r["planned"]}'] for r in profiles]
    sections = [("S1", f"Table S1. All {len(profiles)} eligible trait estimates. Sample SD describes repeated complete-domain scores, not between-model uncertainty. A displayed 0.00 may be rounded; unrounded values are in the CSV.",
                 ["Model", "Domain", "Mean", "Sample SD", "Minimum", "Maximum", "Complete/planned"], score_rows)]
    common = {r["model_id"]: r for r in rows("common_item_agreement.csv")}
    agreement = []
    for row in rows("item_agreement.csv"):
        if not row["numeric_agreement"]:
            continue
        agreement.append([row["model"], row["valid_sets"], row["repeated_numeric_items"], rounded(100 * float(row["numeric_agreement"]), 1),
                          common[row["model_id"]]["common_items"], rounded(100 * float(common[row["model_id"]]["agreement"]), 1),
                          rounded(100 * float(row["applicability_agreement"]), 1)])
    sections.append(("S2", "Table S2. Agreement for all 53 configurations with repeated numeric items. GPT-6 Luna has no repeated numeric item; Llama 3.1 8B has only one usable response. Percentages are equal-item pair agreement, without chance correction. Common-item results concern the same fourteen items, not the full questionnaire.",
                     ["Model", "Usable responses", "Own-set items", "Own-set agreement (%)", "Common items", "Common agreement (%)", "Applicability agreement (%)"], agreement))
    configurations = [[r[k] for k in ("model", "developer", "api_id", "planned", "output_cap", "temperature", "reasoning", "json_control", "generation_seed")] for r in rows("model_configurations.csv")]
    sections.append(("S3", "Table S3. All 55 requested model identities and generation controls. Empty reasoning objects mean no reasoning field was sent. These describe the submitted interface, not verified backend computation or immutable weights. Repetition blocks use scheduling seeds, not generation seeds.",
                     ["Model", "Developer label", "Requested identifier", "Planned attempts", "Output-token cap", "Temperature", "Reasoning request", "JSON request", "Generation seed"], configurations))
    coverage = [[r["model"], r["valid_sets"], r["planned"], r["minimum_n"], *[r[k] for k in ("E", "A", "C", "ES", "I")], r["eligible_traits"]] for r in rows("coverage.csv")]
    sections.append(("S4", "Table S4. Text equivalent of the Appendix A coverage figure, including configurations with no eligible score. E = Extraversion; A = Agreeableness; C = Conscientiousness; ES = Emotional Stability; I = Intellect/Imagination. Domain cells are complete-assessment counts, not scores.",
                     ["Model", "Usable", "Planned", "Required per domain", "E", "A", "C", "ES", "I", "Eligible domains"], coverage))
    settings = [[r["setting"], r["trait"], r["models"], rounded(r["median"])] for r in rows("setting_summary.csv") if int(r["models"])]
    sections.append(("S5", "Table S5. Equal-model medians within each repeat-count setting. No three-repeat configuration qualifies for Conscientiousness, so no score is entered for that setting-domain pair. Model identities differ across settings.",
                     ["Setting", "Domain", "Eligible configurations", "Median"], settings))
    sensitivity = [[r["trait"], rounded(100 * float(r["required_fraction"]), 0) + "%", r["models"], rounded(r["median"]), rounded(r["range"])] for r in rows("coverage_sensitivity.csv")]
    sections.append(("S6", "Table S6. Coverage-threshold sensitivity, always requiring at least three complete scores. Different thresholds select different model sets; exact member IDs are retained in coverage_sensitivity.csv.",
                     ["Domain", "Required share of planned attempts", "Eligible configurations", "Median", "Range of means"], sensitivity))
    reasons = {"m37": "Setup reasoning-control rejection, rate limits, and truncated output", "m47": "Setup requests rejected by study quota", "m55": "Setup truncated at all three tested output caps; no main attempts"}
    exclusions = [[r["model_id"], r["model"], r["api_id"], reasons[r["model_id"]]] for r in rows("candidates.csv") if r["main_tested"] != "True"]
    sections.append(("S7", "Table S7. Three setup-only candidates in the original 460-attempt comparison. Step's three setup configurations count as one candidate. Subsequent instruction-pilot records are separate from this comparison. Claude Fable 5.1 was considered during coverage planning but received no setup or main inference and is outside this screened roster.",
                     ["Candidate ID", "Model", "Requested identifier", "Reason no main data"], exclusions))
    missing = [[r["item"], r["text"], r["trait"], r["nulls"], rounded(100 * int(r["nulls"]) / int(r["valid_sets"]), 1)] for r in rows("item_missingness.csv")]
    sections.append(("S8", f"Table S8. Explicit non-applicable marks across {summary['usable_sets']} usable questionnaires. Failed requests are not included as non-applicability. Counts here are response-weighted, so ten-repeat configurations contribute more occasions than three-repeat configurations.",
                     ["Item", "Published statement", "Domain", "Non-applicable count", "Share of usable questionnaires (%)"], missing))
    ordinal = rows("deep/ordinal_profiles.csv")
    ordinal_rows = []
    for mid in sorted({r["model_id"] for r in ordinal}):
        group = [r for r in ordinal if r["model_id"] == mid]
        ordinal_rows.append([group[0]["model"], group[0]["joint_complete_n"], *["Yes" if r["first_order_dominates_E"] == "True" else "Not established" for r in group]])
    sections.append(("S9", "Table S9. First-order dominance over Extraversion in observed keyed categories. A positive result preserves a larger mean under every strictly increasing recoding of the keyed categories. Joint-complete occasions keep content and occasions matched; this is not a latent-trait calibration. Full CDF margins are in ordinal_profiles.csv.",
                     ["Model", "Joint-complete occasions", "Agreeableness dominates E", "Conscientiousness dominates E", "Intellect/Imagination dominates E"], ordinal_rows))
    stability = [[r[k] for k in ("setting", "trait", "eligible_models", "all_model_pairs", "evaluable_non_tied_pairs", "stable_at_80", "stable_at_90", "stable_at_95", "stable_at_100")] for r in rows("deep/stability_summary.csv")]
    sections.append(("S10", f"Table S10. Equal-three-score stability in every setting. Cutoffs refer to fractions of all Cartesian pairs of observed subsets, not confidence levels. Evaluable pairs need unequal full-sample means and multiple subsets for both models. Subset-pair ties remain in the denominator but do not retain a strict ordering. The three-repeat setting has no evaluable pairs. All {len(rows('deep/pair_stability.csv')):,} pairwise records, including non-evaluable cases, are retained in pair_stability.csv.",
                     ["Setting", "Domain", "Models", "All model pairs", "Evaluable pairs", "Stable at 80%", "Stable at 90%", "Stable at 95%", "Stable at 100%"], stability))
    bound_rows = []
    bounds = rows("deep/completion_bounds.csv")
    directions = {r["model_id"]: r for r in rows("deep/bounded_directions.csv")}
    for model in rows("model_configurations.csv"):
        group = [r for r in bounds if r["model_id"] == model["model_id"]]
        bound_rows.append([model["model"], *[rounded(r["lower"]) + "-" + rounded(r["upper"]) for r in group],
                           "Guaranteed" if directions[model["model_id"]]["all_three_guaranteed"] == "True" else "Not guaranteed"])
    sections.append(("S11", "Table S11. Hypothetical numerical-completion intervals for all 55 configurations, using all planned slots. Unknown item positions, including nulls and failed requests, range from 1 to 5. These are bounds, not imputed trait estimates or confidence intervals. Guaranteed means each A/C/I lower bound exceeds the E upper bound under this coding. Not guaranteed includes contrary or inconclusive evidence.",
                     ["Model", "Extraversion", "Agreeableness", "Conscientiousness", "Emotional Stability", "Intellect/Imagination", "All three directions"], bound_rows))
    polarity = [[r["trait"], r["models"], rounded(r["median_positive"]), rounded(r["median_negative"]), rounded(r["median_paired_difference"]), r["negative_higher_models"]] for r in rows("deep/polarity_summary.csv")]
    sections.append(("S12", f"Table S12. Item-orientation diagnostics in the {summary['complete_profiles']} complete-profile models using fully numeric responses, with equal model weight. The median paired difference is not the difference between the two marginal medians. Content and wording orientation were not experimentally separated.",
                     ["Domain", "Models", "Median positive-keyed mean", "Median reversed-negative mean", "Median within-model negative minus positive", "Models with negative higher"], polarity))
    participation = [[r["model"], r["recorded_main_slots"], "Yes" if r["all_50_items_in_every_main_request"] == "True" else "Setup only",
                      "Yes" if r["all_5_domains_processed_each_slot"] == "True" else "No main data", r["usable_responses"], r["eligible_domains"],
                      "Yes" if r["numeric_agreement_evaluable"] == "True" else "Insufficient support"] for r in rows("test_participation.csv")]
    sections.append(("S13", "Table S13. Original-comparison test participation for all 58 screened identities. Every one of its 55 main-tested configurations received all fifty IPIP items and had all five domains processed on every recorded attempt. Receipt of a full questionnaire does not mean every attempt succeeded or every domain was scoreable. The three setup-only candidates received no main test in that collection; subsequent pilot records are separate. No behavioral, interview, or temporal test was administered.",
                     ["Model", "Main slots", "Full instrument request verified", "All domains processed", "Usable maps", "Eligible domains", "Numeric agreement evaluable"], participation))
    provenance = [[r["model"], r["service"], r["request_records"],
                   "Direct API" if r["provider_constraints"] == "null" else r["provider_constraints"],
                   r["returned_provider_counts"], r["provider_field_missing"], r["requested_service_tier"],
                   r["first_request_utc"], r["last_request_utc"]] for r in rows("request_provenance.csv")]
    sections.append(("S14", "Table S14. Recorded API service, routing restrictions, returned provider-label counts, and main collection windows for all 55 configurations. Request records include service retries, failed outcomes, and the interrupted record; they are not counts of usable questionnaires. The routing column shows provider inclusion/order, fallback, and parameter-support controls from sent payloads; full requests also retain price caps. All 45 routed configurations requested one provider tag and disabled fallback. Missing provider fields remain missing, including on direct APIs. UTC windows use recorded client request-start times. Labels and requested controls do not verify immutable weights, hardware, or hidden provider settings. Setup and instruction-pilot records are excluded.",
                     ["Model", "API service", "Main request records", "Requested provider restrictions", "Returned provider labels and counts", "Records without provider label", "Requested service tier", "First main request UTC", "Last main request UTC"], provenance))
    for identifier, caption, columns, values in sections:
        markup, markdown = table(identifier, caption, columns, values)
        page.append(markup)
        md.append(markdown)
    notes = [
        ("Formal sensitivity methods", "Numeric agreement averages the fraction of equal unordered answer pairs within each repeatedly numeric item. An item with n numeric answers has n(n-1)/2 such pairs. Applicability agreement applies the same pair calculation to numeric-versus-null flags over all fifty items and requires at least two usable maps. For the category-spacing check, F_T(k) is the observed fraction of keyed ratings in trait T at or below category k, using joint-complete responses. First-order dominance over Extraversion requires F_T(k) <= F_E(k) for k=1,2,3,4, with at least one strict inequality. For any strictly increasing recoding g, mean(g(T))-mean(g(E)) = sum over k=1..4 of [g(k+1)-g(k)]*[F_E(k)-F_T(k)]. Positive category increments and nonnegative cumulative margins therefore preserve the larger observed mean. The recoding applies to keyed categories after reverse scoring; it does not calibrate latent psychological traits."),
        ("Calculation of missing-answer limits", "For known keyed sum S, u unknown positions, and R planned attempts, the lower and upper possible domain averages are (S+u)/(10R) and (S+5u)/(10R). Unknown positions include explicit nulls and all positions in unusable requests. These limits target a hypothetical average over all planned positions, distinct from the reported mean over complete-domain occasions. They do not assume a non-applicable answer conceals a true numeric rating. A direction is guaranteed under this coding only when one domain's lower limit exceeds the other's upper limit. This question differs from recoding observed categories; passing the two checks separately does not imply simultaneous invariance to both changes."),
        ("Common-item support", "The shared items are " + ", ".join(map(str, details["common_item_ids"])) + f". They include six Intellect/Imagination, three Extraversion, three Conscientiousness, two Agreeableness, and no Emotional Stability items. All {summary['complete_profiles']} complete-profile configurations separately share repeated numeric answers on every one of the fifty items. Pairwise comparisons reuse responses and are descriptive, not independent experiments."),
        ("Reporting and recovery sensitivity", f"Trait-wise eligibility is a retrospective reporting change. Requiring complete domains on every planned attempt retains 112 rather than {summary['reported_trait_estimates']} estimates. Strict parsing alone retains 157. Format recovery adds {summary['format_recovered_sets']} interpretable maps without filling missing answers. All accepted Gemma 3 4B and Llama 3.2 1B maps require recovery. The largest mean change among pairs eligible with and without recovery is 0.05 for MiniMax M2.5 Intellect/Imagination. The joint-complete check retains the same {summary['complete_profiles']} complete-profile models and the same 20-model A/C/I-above-E pattern."),
        ("Correction of two omitted final braces", "The earlier 420-response version excluded two normally finished Llama 3.2 1B replies that already contained all fifty original item IDs and all fifty ratings. Adding only the missing final closing brace makes those complete maps readable. An independent token reader confirms every value directly from the unclosed source. This raises usable responses to 422 and eligible estimates to 178. Three other replies omit item 2 and one includes values outside 1-5; those remain excluded. Token-limited responses remain excluded. Earlier outputs and the full exclusion audit are preserved in archive/v9_pre_response_repair/ and results/overall/exclusion_audit/. No failed attempt was rerun or replaced."),
        ("Coverage planning and limits", "Artificial Analysis supplied a public model-coverage reference, not personality measurements. The tested identities are not equivalent to its high/max reasoning-effort entries. The sample is purposive and resource-limited. Setup completeness and access constrained admission, while numeric trait magnitude did not. The research package preserves candidate decisions, failed setup attempts, schedules, and earlier publications."),
        ("Data and reproduction", "The package includes results/overall/ CSVs, all retained source responses, the exact request configurations, independent scoring verification, and source snapshots. README.md gives offline reproduction commands. DATA_DICTIONARY.md defines failed versus explicitly non-applicable positions, response IDs, costs, and diagnostic files. A separate instruction-comparison pilot is unfinished and is not included in these manuscript results; its progress and expenditure are recorded separately in results/completion_pilot/progress.json. There is no public persistent repository identifier for this directly distributed package."),
    ]
    for heading, text in notes:
        page.append("<h2>" + heading + "</h2><p>" + html.escape(text) + "</p>")
        md.append("## " + heading + "\n\n" + text)
    page.append("<h2>Exact administered prompt</h2><pre>" + html.escape(prompt) + "</pre>")
    md.append("## Exact administered prompt\n\n```text\n" + prompt + "\n```")
    (ROOT / "supplement.md").write_text("\n\n".join(md) + "\n")
    (ROOT / "supplement.html").write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + title + "</title><style>" + CSS + "</style></head><body><main>" + "\n".join(page) + "</main></body></html>\n")
    write_json(OUT / "supplement_tables.json", {identifier: {"caption": caption, "columns": columns, "rows": values} for identifier, caption, columns, values in sections})
    source = manuscript.replace("## Data and Disclosure {-}", "## Data and Disclosure {-}\n\n[Full supplementary tables, questionnaire, and settings](supplement.html).")
    result = subprocess.run(["pandoc", "--from=markdown", "--to=html5", "--standalone", "--mathml", "--metadata", "lang=en", "--metadata", "pagetitle=" + paper_title], input=source, text=True, capture_output=True, check=True)
    (ROOT / "manuscript.html").write_text(result.stdout.replace("</head>", "<style>" + CSS + "</style></head>"))
    print(f"Generated {len(sections)} all-study tables, {len(profiles)} scores, 55 settings, 58 participation rows, and exact prompt")


if __name__ == "__main__":
    main()
