#!/usr/bin/env python3
"""Text-readable, semantically marked data supplement and manuscript HTML."""

import csv
import html
import json
import subprocess
from pathlib import Path

from api_support import ROOT, write_json
from reporting import rounded
from release_version import RELEASE_VERSION

OUT = ROOT / "results/modern"
CSS = """body{max-width:78rem;margin:2rem auto;padding:0 1rem;font:17px/1.55 system-ui,sans-serif;color:#17222b;background:white}
h1,h2,h3{line-height:1.25}a{color:#064f91}table{border-collapse:collapse;width:100%;font-size:.9rem;margin:1rem 0 2rem}
caption{text-align:left;font-weight:650;padding:.6rem 0}th,td{padding:.45rem;border:1px solid #8b949b;text-align:left;vertical-align:top;overflow-wrap:anywhere}
thead th{background:#e9eff3}tbody th{font-weight:500}pre{white-space:pre-wrap;overflow-wrap:anywhere;padding:1rem;background:#f1f4f6}
img{max-width:100%;height:auto}.scroll{overflow-x:auto}:focus-visible{outline:3px solid #a34800;outline-offset:3px}
@media print{body{font-size:11pt;max-width:none}tr{break-inside:avoid}thead{display:table-header-group}}
"""


def rows(name):
    with (OUT / name).open() as stream:
        return list(csv.DictReader(stream))


def table(identifier, caption, columns, values):
    headers = "".join(f'<th scope="col">{html.escape(column)}</th>' for column in columns)
    body = ""
    for row in values:
        body += "<tr>" + "".join((f'<th scope="row">{html.escape(str(value))}</th>' if i == 0 else
                                 f'<td>{html.escape(str(value))}</td>') for i, value in enumerate(row)) + "</tr>\n"
    markup = f'<div class="scroll" tabindex="0" role="region" aria-label="{identifier}"><table id="{identifier}"><caption>{html.escape(caption)}</caption><thead><tr>{headers}</tr></thead><tbody>{body}</tbody></table></div>'
    markdown = caption + "\n\n| " + " | ".join(columns) + " |\n|" + "---|" * len(columns) + "\n"
    markdown += "\n".join("| " + " | ".join(str(value).replace("|", "\\|") for value in row) + " |" for row in values) + "\n"
    return markup, markdown


def main():
    current = ROOT / "results/current_manifest.json"
    if current.exists() and json.loads(current.read_text()).get("cohort") == "overall":
        raise SystemExit("Use generate_overall_supplement.py for the current full-study publication.")
    manifest = json.loads((ROOT / "data/modern/frozen_manifest.json").read_text())
    title = "Supplementary Materials: LLM Personality IPIP-50 Comparison"
    explanation = (f"Companion package {RELEASE_VERSION}. Tables S1-S3 provide text equivalents and reproducible controls for the selected configurations. "
                   "Scores use the 1-5 coded response metric. Ranges are observed minima/maxima, not confidence intervals. "
                   "All means use unrounded observations; displayed values use decimal half-up rounding.")
    page = [f"<h1>{title}</h1><p>{explanation}</p>"]
    md = ["# " + title, explanation]
    score_rows = []
    profiles = rows("reported_profiles.csv")
    for row in profiles:
        score_rows.append([row["model"], row["trait"], rounded(row["mean"]), rounded(row["sd"]),
                           rounded(row["minimum"]), rounded(row["maximum"]), row["n"]])
    sections = [("S1", "Table S1. All 31 reported trait estimates. Each count is out of five planned attempts; zero SD means identical complete-domain scores before rounding.",
                 ["Model", "Domain", "Mean", "Sample SD", "Minimum", "Maximum", "Complete assessments"], score_rows)]
    agreement_rows = []
    for row in rows("common_item_agreement.csv"):
        agreement_rows.append([row["model"], row["own_item_count"], rounded(100 * float(row["own_item_agreement"]), 1),
                               row["common_items"], rounded(100 * float(row["common_item_agreement"]), 1),
                               f'{row["minimum_item_n"]}-{row["maximum_item_n"]}'])
    sections.append(("S2", "Table S2. Conditional numeric agreement on each model's own repeatedly answered items and the common 25-item intersection. GPT-6 Luna has no repeatedly numeric item and no numeric agreement estimate. Percentages are not chance-corrected reliability coefficients.",
                     ["Model", "Own-set items", "Own-set agreement (%)", "Common items", "Common-set agreement (%)", "Numeric repeats per common item"], agreement_rows))
    setting_rows = []
    for model in manifest["models"]:
        if model["service"] == "openai":
            reasoning = {"effort": model["reasoning_effort"]}
            mode = "text.format = json_object"
        elif model["service"] == "gemini":
            reasoning = model.get("thinking_config", {})
            mode = "responseMimeType = application/json"
        else:
            reasoning = model.get("reasoning_request", {})
            mode = "response_format = json_object" if model.get("json_mode") else "Prompt only"
        setting_rows.append([model["label"], model["model"], json.dumps(reasoning, sort_keys=True), mode,
                             str(model["max_output_tokens"]), "Not requested", "Not requested"])
    sections.append(("S3", "Table S3. Submitted identifiers and generation-control requests. These values describe the request interface, not independently observed backend settings or weights. All eleven models received the same study prompt. The main schedule used shuffled blocks, not generation seeds.",
                     ["Model", "Requested identifier", "Reasoning request", "Requested JSON control", "Requested output-token cap", "Temperature", "Generation seed"], setting_rows))
    for identifier, caption, columns, values in sections:
        markup, markdown = table(identifier, caption, columns, values)
        page.append(markup)
        md.append(markdown)
    analysis = json.loads((OUT / "reader_review_analysis.json").read_text())
    description = ("The common set consists of item IDs " + ", ".join(map(str, analysis["common_item_ids"])) + ". "
                   "It includes ten Intellect/Imagination, seven Agreeableness, five Conscientiousness, three Extraversion, and no Emotional Stability items. "
                   "This selected support does not represent the whole instrument. Paired comparisons still reuse the same assessments.")
    page += ["<h2>Common-item support</h2><p>" + description + "</p>", "<h2>Exact administered prompt</h2><pre>" + html.escape(manifest["prompt"]) + "</pre>"]
    md += ["## Common-item support\n\n" + description, "## Exact administered prompt\n\n```text\n" + manifest["prompt"] + "\n```"]
    (ROOT / "supplement.md").write_text("\n\n".join(md) + "\n")
    (ROOT / "supplement.html").write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + title + "</title><style>" + CSS + "</style></head><body><main>" + "\n".join(page) + "</main></body></html>\n")
    write_json(OUT / "supplement_tables.json", {identifier: {"caption": caption, "columns": columns, "rows": values}
                                               for identifier, caption, columns, values in sections})
    source = (ROOT / "ipip50_comparison.md").read_text()
    source = source.replace("## Data and Disclosure {-}", "## Data and Disclosure {-}\n\n[Supplementary tables, questionnaire, and settings](supplement.html).")
    result = subprocess.run(["pandoc", "--from=markdown", "--to=html5", "--standalone", "--mathml", "--metadata", "lang=en",
                             "--metadata", "pagetitle=LLM Personality: IPIP-50 Comparison"], input=source, text=True, capture_output=True, check=True)
    (ROOT / "manuscript.html").write_text(result.stdout.replace("</head>", "<style>" + CSS + "</style></head>"))
    print("Generated text-readable manuscript HTML and supplement: 31 score rows, 10 common-item rows, 11 configuration rows, exact prompt")


if __name__ == "__main__":
    main()
