# LLM Personality: A Comparative Study Using IPIP-50

## Current manuscript, ALL-3

ALL-3 simplifies the abstract, methods explanations, discussion, and conclusion without changing the completed comparison's observations or scores. Formal sensitivity definitions remain in the supplement. The full model chart now occupies Appendix A; tables and the smaller result chart stay with their discussion. Table 4 uses concrete comparison examples instead of the dense threshold-count table, whose full data remain in Supplementary Table S10. No running header or horizontal header rule is present.

**Separate follow-up status:** the authorized instruction-comparison pilot has 43 of 45 planned main administrations recorded, including one failed request. Two Step requests remain unsent because the current routing credential returns HTTP 401. Its unfinished outcomes are not included in the manuscript's 460-attempt results. `results/completion_pilot/progress.json` records current progress and cumulative accounting.

The paper describes **all 55 main-tested configurations from 17 developer labels**, with **460 main attempts and 420 usable responses**. It retains the same questionnaire, prompt, scoring key, and raw observations. Its unified, retrospective trait-wise reporting rule requires at least three complete domain scores and at least half the planned attempts. Distinct requested configurations remain distinct; answers are not pooled as interchangeable model replicates.

- 58 screened identities; 55 main-tested; three setup-only candidates.
- 39 configurations with ten attempts, eleven with five, five with three.
- 17,840 numeric ratings, 3,160 explicit nulls, and 1,471 complete domain assessments.
- 173 eligible model-trait estimates across 46 configurations; 21 complete five-trait profiles.
- Twenty complete profiles have A/C/I means above E; Gemma 3 4B is the exception.
- Fourteen shared items across 53 configurations; 186 strict pairwise agreement-order reversals relative to own-item support.
- Thirteen supplementary tables include every eligible score, all 55 requested identities/settings, the full coverage roster, agreement, missingness, sensitivity, setup-only exclusions, and deeper analyses.

ALL-2 adds an explicit participation audit, equal-three-score comparisons, ordinal sensitivity, hypothetical numerical-completion bounds, and item-orientation analysis. The paper now distinguishes a recurring broad profile pattern from fragile fine-grained rankings. Eighteen complete profiles preserve all three A/C/I-above-E directions under every increasing recoding of the observed keyed categories. Under the original coding, 26 configurations preserve those directions for every bounded numerical completion, including nine without complete profiles. Within the ten-repeat setting, 60.0%-72.1% of evaluable pairwise orders meet the 95% observed-subset stability cutoff. That cutoff is not a confidence level. The running header and rule were removed at the user's request.

The findings concern conditional questionnaire self-ratings. There is no behavioral validation, human percentile interpretation, causal generation-setting comparison, or exhaustive coverage of Artificial Analysis. In the original comparison, GLM 5.3 Flash, Gemini 3.1 Pro, and Step 3.7 Flash had setup records only; all three subsequently entered the separate instruction pilot. Claude Fable 5.1 was considered but never tested.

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
- `MODEL_TEST_COVERAGE.md`: every candidate's actual test participation, completeness, and evaluability.
- `results/overall/deep/`: all deeper-analysis records, including 1,799 pair comparisons and independent raw-response verification.
- `release/LLM_Personality_Research_ALL-3.zip`: checksummed directly distributed package; no public persistent identifier assigned.

User-facing Desktop files are `LLM_Personality_Comparison_DRAFT.pdf`, `LLM_Personality_Supplement.html`, and `LLM_Personality_Research_ALL-3.zip`. The verification report records the final PDF page count and hashes. Earlier delivered ZIPs remain preserved.

## Reproduce from saved records, without inference purchases

Run from this paper directory:

```bash
python3 -B -m unittest -v test_study test_recovery test_revision test_full_audit test_modern_io test_reader_review test_overall test_deeper_analysis
DYLD_LIBRARY_PATH="/opt/homebrew/opt/expat/lib${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH}" python3 -B analyze_overall.py --figure
python3 -B overall_details.py
python3 -B audit_test_participation.py
python3 -B deeper_analysis.py
python3 -B verify_deeper_analysis.py
python3 -B prepare_reader_edit.py
python3 -B completion_progress.py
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

`verify_overall.py` independently reads literal values from terminal raw responses, uses a separately transcribed key and rational arithmetic, checks every domain/profile, raw keyed exports, request history, frozen hashes, support analyses, all supplementary values, and cost accounting for the original comparison. Its PDF mode checks both image pixel maps, 65 numeric table entries including the signed example difference, twelve source links, page bounds, absence of a running header/rule, and optionally Desktop identity. `verify_deeper_analysis.py` separately reconstructs all 460 raw outcomes and independently checks all 275 bounds, 63 ordinal contrasts, 105 orientation cells, 173 three-score subset distributions, and 1,799 within-setting pairs. `audit_overall_paper.py` checks named prose findings and source integrity, and requires the current manuscript to match the completed sentence reading. Its `--record-review` flag is for recording an actual new reading after edits, not routine reproduction.

The package smoke test extracts into a fresh directory with no credential files, removes credential-like environment variables, blocks Python networking, runs the all-study analysis/verification, and compares regenerated CSV and HTML bytes. It is a same-environment reproduction, not an independent new experiment.

Repository checks, from the repository root:

```bash
./scripts/quality_check.sh papers/llm-personality-comparison/ipip50_comparison.md
./scripts/verify_references.sh papers/llm-personality-comparison/ipip50_comparison.md
```

## Collection and budget

The original comparison is complete and has **603 generation-request records**, including setup, retries, and earlier editorial inference. `results/overall/costs.csv` and `budget.json` reconstruct its approximately **$0.94232365461** conservative baseline. That figure excludes the later pilot.

The user subsequently authorized up to **$1 additional** inference and supplied a new key. The new cumulative ceiling is approximately **$1.94232365461**. At ALL-3, the unfinished pilot has **51 request records** and a conservative ledger of **$0.285703614425**, giving approximately **$1.228027269035 cumulative**. The remaining additional authorization is approximately $0.7143; it is not a claim about the inaccessible key's live balance. The network-failed Step request retains its full reservation and is not replayed. Both new-provider setup repairs and the service-failure retry are included. No paid calls were made for this wording/layout revision.

The five main-data sources are `data/`, `data/revision_v2/`, `data/modern/`, `data/frontier/`, and `data/affordable_additions/`. `data/step_followup/` and `data/step_8192/` contain setup-only Step cap repairs. Their failed setups do not become additional candidate identities or main observations. All executed collection code and raw records remain preserved.

## Earlier work and safe historical access

`archive/v1/` preserves the original strict analysis; `archive/v2/` the preceding whole-profile publication; `archive/v3_pre_reader50/` the initial modern draft; `archive/v4_pre_factcheck/` the fifty-perspective revision; `archive/v5_pre_reader_edit/` FC-1 before simplification; `archive/v6_pre_overall/` the intermediate reader edit; `archive/v7_pre_deeper_analysis/` the ALL-1 scientific text/results; and `archive/v8_pre_plain_language/` ALL-2 before this edit. Earlier ZIPs are preserved separately.

`READER_REVIEW_50.md` and `reviews/reader50/` document the completed earlier eleven-model revision's fifty simulated perspectives. They are historical, not fifty independent human reviews of ALL-3. `results/factcheck/` and the archived `FACT_CHECK.md` retain the preceding 61-assertion/source audit. The current manuscript audit has its own outputs.

Legacy checks `verify_revision.py` and `full_audit.py` explicitly target historical data/publications. Modern-only scripts remain available for their stored analyses but are not current manuscript verification commands. `publish_modern.py` and `generate_supplement.py` refuse to overwrite a current overall publication. Use the overall commands above.

Private ignored `.env` and `.env.router` files are excluded from every package; all local credential values are scanned against package payloads before writing. Changes remain local and uncommitted.
