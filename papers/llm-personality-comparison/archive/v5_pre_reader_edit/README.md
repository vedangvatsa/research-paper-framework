# LLM Personality: A Comparative Study Using IPIP-50

## Current paper

**Fact-checked revision FC-1.** The subsequent raw-data and primary-source audit is documented in `FACT_CHECK.md`. It confirms the primary numerical results and corrects attribution, control descriptions, access scope, and the total of two common-item ordering reversals. `archive/v4_pre_factcheck/` preserves the preceding R50-1 publication. That earlier revision completed fifty simulated reader perspectives, documented in `READER_REVIEW_50.md`; its raw critiques remain historical records.

The expanded manuscript compares **eleven recent configurations from eight developers**, with five questionnaire attempts each. It contains a substantive narrative literature review, three tables, two trait-profile figures, item-level interpretations, coverage sensitivity, and a conclusion answering the three research questions. Its eleven references include eight research sources and three instrument/scoring sources.

- Twelve candidates screened; Gemini 3.1 Pro could not be accessed with the study's setup credentials.
- Fifty-five main attempts, yielding 54 interpretable response sets.
- 2,035 numeric ratings, 665 explicit non-applicable answers, and 151 complete domain assessments.
- Thirty-one reported model-trait estimates, each with at least three complete domain assessments. All reported means and sample SDs are present.
- Three complete five-trait profiles: Gemini 3.5 Flash-Lite, Qwen3.8 Max Prime, and MiniMax M3.
- GPT-6 Luna remains in the coverage roster but has insufficient repeated numeric evidence for any reported trait estimate.

The target is the mean among fully answered domain assessments under one assistant-self instruction. Trait-wise reporting retains partial evidence but does not eliminate selection by answerability. These are prompt-conditioned self-ratings, not human personality, capability scores, or a universal ranking.

The modern cohort is **not pooled** with the historical 39-model comparison. The earlier manuscript and exports remain archived.

## Read the outputs

- `ipip50_comparison.md`, `template.pdf`: current fact-checked manuscript and PDF; the verified page count is recorded in `results/modern/verification.json`.
- `/Users/vedang/Desktop/LLM_Personality_Comparison_DRAFT.pdf`: byte-identical user-facing PDF.
- `results/model_profiles.csv`, `results/profile_table.md`: all 31 eligible trait estimates, including mean, SD, and n; no invented missing scores.
- `results/coverage.csv`: complete-domain counts for all eleven main-tested models.
- `results/model_configurations.csv`: twelve screened configurations, identities, and coverage status.
- `results/excluded_models.csv`: two candidates with no reported trait estimates; partial-profile models remain in the main comparison.
- `results/unreported_traits.csv`: the 24 main-panel model-trait combinations below the reporting threshold.
- `results/modern/`: full modern analysis, item data, sensitivity rosters, and verification reports.
- `figures/modern/`: the two current trait figures. Bars are observed ranges, not confidence intervals.
- `literature/REVIEW_NOTES.md`, `literature/source_manifest.json`: source-to-claim notes and retrieved primary-text provenance.
- `DRAFT_REVIEW.md`, `CORRECTNESS_AUDIT.md`: review changes, actual checks, and their limits.
- `READER_REVIEW_50.md`, `reviews/reader50/`: all fifty perspectives, raw suggestions, and evidence-based resolutions, including rejected incorrect numerical recommendations.
- `supplement.html`, `supplement.md`, `manuscript.html`: text-readable materials; the supplement has all plotted values, exact prompt, and requested controls with semantic table headers.
- `DATA_DICTIONARY.md`: stable record IDs, missing-value definitions, source provenance, and reproduction instructions.
- `FACT_CHECK.md`, `results/factcheck/record_claims.json`, `literature/factcheck/`: corrections, computed-claim checks, and fresh primary-source snapshots.
- `release/LLM_Personality_Research_FC-1.zip`: current directly distributed, checksummed package. The earlier R50-1 ZIP is preserved separately. A public persistent identifier has not been assigned.
- `modern_protocol.md`, `analysis_modern_notes.md`: design rationale, deviations, evidence audit, and metric definitions.
- `results/current_manifest.json`: current alias-to-source mapping and file hashes.

## Reproduce without purchasing inference

Run from this directory:

```bash
python3 -B -m unittest -v test_study test_recovery test_revision test_full_audit test_modern_io test_reader_review
DYLD_LIBRARY_PATH="/opt/homebrew/opt/expat/lib${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH}" python3 -B analyze_modern.py --figure --quiet
python3 -B reader_review_analysis.py
python3 -B generate_supplement.py
python3 -B verify_modern.py
python3 -B build_tex.py --compile
python3 -B inspect_pdf.py --desktop
python3 -B verify_modern.py --pdf --desktop
python3 -B fact_check.py
python3 -B publish_modern.py
python3 -B publish_modern.py --verify
python3 -B build_research_package.py --smoke-test --desktop
```

The process-local library setting fixes this machine's Python/Expat linkage for Matplotlib. Other environments may not need it. The scripts use retained observations and cached source material; they do not call inference APIs. The builder needs Pandoc, Tectonic, and the shared ICLR style in `../agent-infrastructure-stack/`. PDF checks use PyMuPDF. `document_reader_review.py` belongs to the earlier R50-1 review workflow and is not rerun to relabel that historical review as a new review of FC-1.

`verify_modern.py` and `audit_modern_details.py` independently read raw answers, use a separately transcribed scoring key and rational arithmetic, check secondary statistics and request history, and reconstruct costs with decimal arithmetic. They also check common-item agreement and all supplementary values/headers against retained records. `--pdf` checks 90 printed numeric values, both embedded figure pixel maps, eleven source links, and page bounds; `--desktop` additionally checks the local Desktop copy. Re-run publication after verification so aliases receive the latest report. The archive smoke test runs the retained-data pipeline in a fresh extraction without credentials and with Python network access blocked. It is a same-environment reproducibility test, not an independent experiment.

Repository-wide editorial checks run from the repository root:

```bash
./scripts/quality_check.sh papers/llm-personality-comparison/ipip50_comparison.md
./scripts/verify_references.sh papers/llm-personality-comparison/ipip50_comparison.md
```

## Collection and budget

The modern schedule is complete. `data/modern/frozen_manifest.json` records the exact prompt, configurations, schedule, and frozen hashes. `data/modern/attempts/` retains setup, main, retry, and review receipts; `data/modern/runs/` identifies the terminal outcome of each questionnaire administration. Reviews are outside the personality dataset.

The user authorized **$1 cumulative**, including historical calls and AI review. After the fifty-perspective review, the unreconciled conservative ledger is **$0.83906886381**; the account-reconciled valuation is **$0.800718025**. Both retain unknown new-call reservations. Direct-provider amounts are token valuations, not verified invoices. See `results/BUDGET_NOTES.md` and `results/modern/budget_verification.json`.

Two earlier complete critiques and ten new five-perspective critiques informed revision. A Gemini review failed with a service error, and an earlier Luna review was truncated; those attempts and costs remain recorded. The fifty lenses are simulated perspectives, not independent human reviewers. Human review and behavioral/psychometric validation remain uncompleted.

## Historical work

- `archive/v1/`: original twenty-model manuscript and strict analysis.
- `archive/v2/`: previous eighteen-complete-profile manuscript and PDF.
- `archive/v2/publication_exports/`: preserved pre-modern aliases and companion documents, with hashes.
- `data/`, `data/revision_v2/`, `results/revision_v2/`, `results/final_audit/`: historical observations, analyses, and independent audit. They describe the earlier 390-attempt comparison.

`python3 -B verify_revision.py` and `python3 -B full_audit.py --pdf` now explicitly check the archived revision-v2 publication. They do not publish historical data over current aliases. Use `analyze_revision.py` without `--publish` to recompute the older analysis. Original strict-analysis commands continue to target `archive/v1/`.

Credentials remain in ignored, owner-only `.env`. Collection/scoring sources and raw observations are preserved; report-generation code is separate. Changes remain local and uncommitted.
