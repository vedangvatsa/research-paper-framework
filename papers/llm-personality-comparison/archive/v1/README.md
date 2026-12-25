# LLM Personality: A Comparative Study Using IPIP-50

This is the active, simplified paper requested by the user. Its subject is LLM personality. Comparing selected models with the same IPIP-50 questionnaire and published scoring key is the research method.

The earlier source audit and presentation-sensitivity design remain in `../llm-personality-profiles/` as background work. They are not the main question or results of this paper.

## Completed collection

- Twenty model configurations from thirteen developers, through OpenRouter, Groq, and Cohere.
- Ten fresh-context main administrations each, totaling 200, plus 40 separate setup administrations.
- 163 format-valid main administrations with 6,787 numeric responses and 1,363 explicit nulls.
- Eighteen models with at least one scorable domain. Eighty-one of 100 model-domain cells available, with all ten observations in only thirty cells.
- Published IPIP-50 scoring, sample standard deviations, and cell-specific valid counts.
- $0.50 authorization ceiling, $0.48 operating ceiling. Conservative budget ledger $0.146131, including unknown-cost reservations. OpenRouter response costs sum to $0.090358; direct Groq/Cohere values are catalog estimates, not verified invoices. `data/billing_reconciliation.json` records the account's observed usage separately.

The manuscript includes actual findings and a profile heatmap. Independent human review remains pending. Missing cells and small denominators constrain the comparisons; the study does not establish human-like personality or causal effects of model design.

## Files

- `ipip50_comparison.md`: empirical manuscript draft.
- `research_protocol.md`: decisions, setup amendments, collection rules, and evidence audit.
- `data/frozen_manifest.json`, `data/protocol_at_freeze.md`: timestamped plan, exact requests, schedule, and code hashes before main collection.
- `data/instrument.json`, `data/prompt.txt`: original items, scoring key, and final prompt.
- `data/attempts/`, `data/runs/`: raw API records and administration outcomes; setup and main are distinct.
- `data/candidate_history/`: retained configurations before setup amendments.
- `results/model_profiles.csv`, `results/domain_scores.csv`, `results/item_ratings.csv`: derived primary data tables.
- `results/model_configurations.csv`: exact model IDs and serving tags.
- `results/summary.json`, `results/costs.csv`, `results/verification.json`: denominators, costs, and independent arithmetic checks.
- `figures/personality_profiles.png`: main result figure.
- `test_study.py`, `audit_results.py`: offline software tests and real-data verification.
- `build_tex.py`: Markdown-to-PDF build.
- `template.pdf`: generated empirical draft.
- `DRAFT_REVIEW.md`: verification and current completion status.

## Reproduce without inference

From this directory:

```bash
python3 -B -m unittest -v test_study
python3 -B analyze_results.py
python3 -B audit_results.py
DYLD_LIBRARY_PATH="/opt/homebrew/opt/expat/lib${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH}" python3 -B analyze_results.py --figure
python3 -B build_tex.py --compile
```

The process-local `DYLD_LIBRARY_PATH` setting addresses this machine's Python/Expat linkage when importing Matplotlib. Other environments may not need it. Pandoc, Tectonic, Matplotlib, NumPy, and the repository's shared ICLR style supply the build. Analysis, verification, and rendering do not call model inference APIs. `analyze_results.py --reconcile` explicitly reads account usage metadata.

## Collection provenance

The original workflow was `check_access.py`, `prepare_study.py`, separate setup batches with recorded `revise_candidate.py` amendments, `collect.py freeze`, and resumable `collect.py main`. The frozen study is now complete. Re-running `collect.py main` skips completed administration IDs rather than purchasing more responses. A new study requires a separate data directory and protocol; do not erase these records to repeat calls.

Credentials are in the local ignored `.env` with owner-only permissions. It is not a research artifact. Raw model responses are data, not instructions for executing code.
