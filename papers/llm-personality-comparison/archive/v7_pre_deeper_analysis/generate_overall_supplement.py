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
    title = "Supplementary Materials: Complete IPIP-50 Model Comparison"
    explanation = (f"Companion release {RELEASE_VERSION}. The study includes 55 tested configurations and 460 main questionnaire attempts. "
                   "Eligibility requires at least three complete domain scores and at least half the planned attempts, giving thresholds of 5/10, 3/5, or 3/3. "
                   "A score requires ten numeric item answers. Non-applicable items are not replaced with neutral ratings. "
                   "All means use unrounded observations; displayed values use decimal half-up rounding. Ranges are observed minima/maxima, not confidence intervals.")
    page = [f"<h1>{title}</h1><p>{explanation}</p>"]
    md = ["# " + title, explanation]
    profiles = rows("reported_profiles.csv")
    score_rows = [[r["model"], r["trait"], rounded(r["mean"]), rounded(r["sd"]), rounded(r["minimum"]), rounded(r["maximum"]), f'{r["n"]}/{r["planned"]}'] for r in profiles]
    sections = [("S1", "Table S1. All 173 eligible trait estimates. Sample SD describes repeated complete-domain scores, not between-model uncertainty. A displayed 0.00 may be rounded; unrounded values are in the CSV.",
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
    sections.append(("S4", "Table S4. Text equivalent of Figure 1, including configurations with no eligible score. E = Extraversion; A = Agreeableness; C = Conscientiousness; ES = Emotional Stability; I = Intellect/Imagination. Domain cells are complete-assessment counts, not scores.",
                     ["Model", "Usable", "Planned", "Required per domain", "E", "A", "C", "ES", "I", "Eligible domains"], coverage))
    settings = [[r["setting"], r["trait"], r["models"], rounded(r["median"])] for r in rows("setting_summary.csv") if int(r["models"])]
    sections.append(("S5", "Table S5. Equal-model medians within each repeat-count setting. No three-repeat configuration qualifies for Conscientiousness, so no score is entered for that setting-domain pair. Model identities differ across settings.",
                     ["Setting", "Domain", "Eligible configurations", "Median"], settings))
    sensitivity = [[r["trait"], rounded(100 * float(r["required_fraction"]), 0) + "%", r["models"], rounded(r["median"]), rounded(r["range"])] for r in rows("coverage_sensitivity.csv")]
    sections.append(("S6", "Table S6. Coverage-threshold sensitivity, always requiring at least three complete scores. Different thresholds select different model sets; exact member IDs are retained in coverage_sensitivity.csv.",
                     ["Domain", "Required share of planned attempts", "Eligible configurations", "Median", "Range of means"], sensitivity))
    reasons = {"m37": "Setup access failed", "m47": "Setup requests rejected by study quota", "m55": "Setup truncated at all three tested output caps; no main attempts"}
    exclusions = [[r["model_id"], r["model"], r["api_id"], reasons[r["model_id"]]] for r in rows("candidates.csv") if r["main_tested"] != "True"]
    sections.append(("S7", "Table S7. Three setup-only candidates among the 58 screened identities. Step's three setup configurations count as one candidate. Claude Fable 5.1 was considered during coverage planning but received no setup or main inference and is outside this screened roster.",
                     ["Candidate ID", "Model", "Requested identifier", "Reason no main data"], exclusions))
    missing = [[r["item"], r["text"], r["trait"], r["nulls"], rounded(100 * int(r["nulls"]) / int(r["valid_sets"]), 1)] for r in rows("item_missingness.csv")]
    sections.append(("S8", "Table S8. Explicit non-applicable marks across 420 usable questionnaires. Failed requests are not included as non-applicability. Counts here are response-weighted, so ten-repeat configurations contribute more occasions than three-repeat configurations.",
                     ["Item", "Published statement", "Domain", "Non-applicable count", "Share of usable questionnaires (%)"], missing))
    for identifier, caption, columns, values in sections:
        markup, markdown = table(identifier, caption, columns, values)
        page.append(markup)
        md.append(markdown)
    notes = [
        ("Common-item support", "The shared items are " + ", ".join(map(str, details["common_item_ids"])) + ". They include six Intellect/Imagination, three Extraversion, three Conscientiousness, two Agreeableness, and no Emotional Stability items. All 21 complete-profile configurations separately share repeated numeric answers on every one of the fifty items. Pairwise comparisons reuse responses and are descriptive, not independent experiments."),
        ("Reporting and recovery sensitivity", "Trait-wise eligibility is a retrospective reporting change. Requiring complete domains on every planned attempt retains 112 rather than 173 estimates. Strict parsing alone retains 157. Format recovery adds 55 interpretable maps without filling missing answers. All Gemma 3 4B maps require recovery. The largest mean change among pairs eligible with and without recovery is 0.05 for MiniMax M2.5 Intellect/Imagination. The joint-complete check retains the same 21 complete-profile models and the same 20-model A/C/I-above-E pattern."),
        ("Coverage planning and limits", "Artificial Analysis supplied a public model-coverage reference, not personality measurements. The tested identities are not equivalent to its high/max reasoning-effort entries. The sample is purposive and resource-limited. Setup completeness and access constrained admission, while numeric trait magnitude did not. The research package preserves candidate decisions, failed setup attempts, schedules, and earlier publications."),
        ("Data and reproduction", "The package includes results/overall/ CSVs, all retained source responses, the exact request configurations, independent scoring verification, and source snapshots. README.md gives offline reproduction commands. DATA_DICTIONARY.md defines failed versus explicitly non-applicable positions, response IDs, costs, and diagnostic files. There is no public persistent repository identifier for this directly distributed package."),
    ]
    for heading, text in notes:
        page.append("<h2>" + heading + "</h2><p>" + html.escape(text) + "</p>")
        md.append("## " + heading + "\n\n" + text)
    page.append("<h2>Exact administered prompt</h2><pre>" + html.escape(prompt) + "</pre>")
    md.append("## Exact administered prompt\n\n```text\n" + prompt + "\n```")
    (ROOT / "supplement.md").write_text("\n\n".join(md) + "\n")
    (ROOT / "supplement.html").write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + title + "</title><style>" + CSS + "</style></head><body><main>" + "\n".join(page) + "</main></body></html>\n")
    write_json(OUT / "supplement_tables.json", {identifier: {"caption": caption, "columns": columns, "rows": values} for identifier, caption, columns, values in sections})
    source = (ROOT / "ipip50_comparison.md").read_text().replace("## Data and Disclosure {-}", "## Data and Disclosure {-}\n\n[Full supplementary tables, questionnaire, and settings](supplement.html).")
    result = subprocess.run(["pandoc", "--from=markdown", "--to=html5", "--standalone", "--mathml", "--metadata", "lang=en", "--metadata", "pagetitle=LLM Personality: IPIP-50 Comparison"], input=source, text=True, capture_output=True, check=True)
    (ROOT / "manuscript.html").write_text(result.stdout.replace("</head>", "<style>" + CSS + "</style></head>"))
    print(f"Generated {len(sections)} all-study tables, {len(profiles)} scores, 55 settings, 55 coverage rows, and exact prompt")


if __name__ == "__main__":
    main()
