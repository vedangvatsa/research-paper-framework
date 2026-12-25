# LLM Personality: A Comparative Study Using IPIP-50

## Current complete-study publication, ALL-1

The paper describes **all 55 main-tested configurations from 17 developer labels**, with **460 main attempts and 420 usable responses**. It retains the same questionnaire, prompt, scoring key, and raw observations. Its unified, retrospective trait-wise reporting rule requires at least three complete domain scores and at least half the planned attempts. Distinct requested configurations remain distinct; answers are not pooled as interchangeable model replicates.

- 58 screened identities; 55 main-tested; three setup-only candidates.
- 39 configurations with ten attempts, eleven with five, five with three.
- 17,840 numeric ratings, 3,160 explicit nulls, and 1,471 complete domain assessments.
- 173 eligible model-trait estimates across 46 configurations; 21 complete five-trait profiles.
- Twenty complete profiles have A/C/I means above E; Gemma 3 4B is the exception.
- Fourteen shared items across 53 configurations; 186 strict pairwise agreement-order reversals relative to own-item support.
- Eight supplementary tables include every eligible score, all 55 requested identities/settings, the full coverage roster, agreement, missingness, sensitivity, and setup-only exclusions.

The findings concern conditional questionnaire self-ratings. There is no behavioral validation, human percentile interpretation, causal generation-setting comparison, or exhaustive coverage of Artificial Analysis. The three setup-only identities are GLM 5.3 Flash, Gemini 3.1 Pro, and Step 3.7 Flash. Claude Fable 5.1 was considered but never tested.

## Read the outputs

- `ipip50_comparison.md`, `template.pdf`, `manuscript.html`: current full-study manuscript.
- `supplement.html`, `supplement.md`: all-study numerical tables, complete prompt, and submitted controls.
- `results/overall/`: canonical combined analysis and independent verification.
- `results/current_manifest.json`: exact mapping and hashes for the twelve top-level publication aliases.
- `figures/overall/`: complete coverage roster and equal-model trait-mean distributions.
- `overall_protocol.md`: retrospective reporting rationale and sensitivity choices.
- `frontier_protocol.md`: final addition/admission plans and setup-only cap repairs.
- `FACT_CHECK.md`, `SENTENCE_AUDIT.md`, `results/overall/claim_audit.json`: current claim support and version-locked sentence reading.
- `DRAFT_REVIEW.md`, `CORRECTNESS_AUDIT.md`: actual checks, ten-lens review, and unresolved measurement limits.
- `DATA_DICTIONARY.md`: identifiers, missingness, denominators, and file definitions.
- `release/LLM_Personality_Research_ALL-1.zip`: checksummed directly distributed package; no public persistent identifier assigned.

User-facing Desktop files are `LLM_Personality_Comparison_DRAFT.pdf`, `LLM_Personality_Supplement.html`, and `LLM_Personality_Research_ALL-1.zip`. The verification report records the final PDF page count and hashes.

## Reproduce from saved records, without inference purchases

Run from this paper directory:

```bash
python3 -B -m unittest -v test_study test_recovery test_revision test_full_audit test_modern_io test_reader_review test_overall
DYLD_LIBRARY_PATH="/opt/homebrew/opt/expat/lib${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH}" python3 -B analyze_overall.py --figure
python3 -B overall_details.py
python3 -B generate_overall_supplement.py
python3 -B verify_overall.py --paper
python3 -B audit_overall_paper.py
python3 -B build_tex.py --compile
python3 -B inspect_pdf.py --desktop
python3 -B verify_overall.py --pdf --desktop
python3 -B publish_overall.py
python3 -B publish_overall.py --verify
python3 -B build_research_package.py --smoke-test --desktop
```

Other environments may omit the Expat library override. Python 3, Pandoc, and PyMuPDF support the retained-data/HTML verification route. NumPy and Matplotlib regenerate figures; Tectonic and the packaged sibling ICLR style rebuild the PDF. No credential is needed. Do not run collection or paid-review scripts as part of reproduction.

`verify_overall.py` independently reads literal values from terminal raw responses, uses a separately transcribed key and rational arithmetic, checks every domain/profile, raw keyed exports, request history, frozen hashes, support analyses, all supplementary values, and cost accounting. Its PDF mode checks both image pixel maps, 53 numeric table entries, twelve source links, page bounds, and optionally Desktop identity. `audit_overall_paper.py` separately checks named prose findings and source integrity, and requires the current manuscript to match the completed sentence reading. Its `--record-review` flag is for recording an actual new reading after edits, not routine reproduction.

The package smoke test extracts into a fresh directory with no credential files, removes credential-like environment variables, blocks Python networking, runs the all-study analysis/verification, and compares regenerated CSV and HTML bytes. It is a same-environment reproduction, not an independent new experiment.

Repository checks, from the repository root:

```bash
./scripts/quality_check.sh papers/llm-personality-comparison/ipip50_comparison.md
./scripts/verify_references.sh papers/llm-personality-comparison/ipip50_comparison.md
```

## Collection and budget

Collection is complete. The overall record has **603 paid HTTP attempt records**, including main, setup, retries, and earlier editorial inference. They are not 603 questionnaire repetitions. `results/overall/costs.csv` lists every retained request exactly once. `results/overall/budget.json` reconstructs the conservative cumulative ledger of approximately **$0.94232365461**, below the $0.98 operating ceiling and the user's **$1 cumulative authorization**. The replacement routing key did not reset expenditure. Unknown costs retain reservations; direct-provider valuations are not verified invoices. No new inference was purchased for the full-study analysis, writing, factual audit, or production.

The five main-data sources are `data/`, `data/revision_v2/`, `data/modern/`, `data/frontier/`, and `data/affordable_additions/`. `data/step_followup/` and `data/step_8192/` contain setup-only Step cap repairs. Their failed setups do not become additional candidate identities or main observations. All executed collection code and raw records remain preserved.

## Earlier work and safe historical access

`archive/v1/` preserves the original strict analysis; `archive/v2/` the preceding whole-profile publication; `archive/v3_pre_reader50/` the initial modern draft; `archive/v4_pre_factcheck/` the fifty-perspective revision; `archive/v5_pre_reader_edit/` FC-1 before simplification; and `archive/v6_pre_overall/` the intermediate reader edit plus preceding modern aliases/documents. Earlier ZIPs are preserved separately.

`READER_REVIEW_50.md` and `reviews/reader50/` document the completed earlier eleven-model revision's fifty simulated perspectives. They are historical, not fifty independent human reviews of ALL-1. `results/factcheck/` and the archived `FACT_CHECK.md` retain the preceding 61-assertion/source audit. The current full-study audit has its own outputs.

Legacy checks `verify_revision.py` and `full_audit.py` explicitly target historical data/publications. Modern-only scripts remain available for their stored analyses but are not current manuscript verification commands. `publish_modern.py` and `generate_supplement.py` refuse to overwrite a current overall publication. Use the overall commands above.

Private ignored `.env` and `.env.router` files are excluded from every package; all local credential values are scanned against package payloads before writing. Changes remain local and uncommitted.
