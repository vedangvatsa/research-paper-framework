# LLM Personality: A Comparative Study Using IPIP-50

## Current comparison

The revised paper contains **eighteen complete five-trait profiles with no missing cells**. Every displayed domain mean and sample SD has at least five observations from ten attempted administrations. Models with insufficient coverage appear in a separate exclusion list rather than as incomplete rows in the main table or figure.

- Forty candidates screened; thirty-nine models from fifteen developers received main testing.
- 390 main administrations, plus 64 separate setup administrations.
- 351 valid rating maps, including 55 format-only recoveries; 15,172 numeric ratings and 2,378 genuine nulls.
- Eighteen models from ten developers in the coverage-qualified comparison, with ninety complete cells and 836 underlying domain scores.
- OpenRouter account usage $0.147837985, leaving $0.352162015 on the $0.50 key allowance.
- Conservative cumulative ledger $0.22658041131, including direct-provider estimates and unknown-cost reserves.

The format recovery and coverage criterion are disclosed post-results changes following the first draft. Numeric answers are never invented. The coverage-selected panel describes the included API configurations and is not representative of every tested model. Independent human review remains pending.

## Main files

- `ipip50_comparison.md`, `template.pdf`: current manuscript and PDF.
- `results/model_profiles.csv`: current complete comparison table, with no missing means or SDs.
- `results/profile_table.md`: generated current Markdown table.
- `figures/revision_v2/complete_profiles.png`: current figure, with no missing cells.
- `results/excluded_models.csv`: all omitted candidates, coverage counts, and reasons.
- `results/model_configurations.csv`: full forty-candidate roster and inclusion status.
- `results/revision_v2/`: full revised analysis, including all profiles, recovery flags, threshold sensitivity, costs, and verification.
- `revision_protocol.md`: post-results changes, additional-cohort plan, setup repairs, and evidence audit.
- `data/revision_v2/frozen_manifest.json`: additional-model requests and 190-slot main schedule.
- `data/frozen_manifest.json`, `data/protocol_at_freeze.md`: unchanged original twenty-model collection.
- `data/attempts/`, `data/runs/`, and their `data/revision_v2/` counterparts: raw responses and attempt history.
- `archive/v1/`: first draft and original strict result tables.
- `DRAFT_REVIEW.md`: checks, review perspectives, and remaining limits.
- `CORRECTNESS_AUDIT.md`, `results/final_audit/`: independent source, raw-response, arithmetic, exclusion, receipt, and rendered-output audit.

## Reproduce the current analysis without inference

```bash
python3 -B -m unittest -v test_study test_recovery test_revision test_full_audit
DYLD_LIBRARY_PATH="/opt/homebrew/opt/expat/lib${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH}" python3 -B analyze_revision.py --figure --publish
python3 -B verify_revision.py
python3 -B build_tex.py --compile
python3 -B inspect_pdf.py --desktop
python3 -B full_audit.py --pdf
```

The process-local library setting addresses this machine's Python/Expat linkage for Matplotlib. Other environments may not need it. These commands use retained observations and do not purchase model responses. `analyze_revision.py --reconcile` explicitly reads account metadata without inference.

`full_audit.py` uses a separately implemented literal reader, independent item-key transcription, exact rational score arithmetic, and decimal cost arithmetic. It checks the current CSV/table values directly against raw records. Its cached official-questionnaire snapshot can be refreshed with `--refresh-source`, which makes only a public-document request. With `--pdf`, it checks every rendered table cell, the figure's embedded pixels, reference annotations, and the Desktop copy.

The original strict analysis remains reproducible with `python3 -B analyze_results.py` followed by `python3 -B audit_results.py`; these now target the archived original output directory and manuscript. They do not overwrite the current comparison.

## Collection history

The first round used `collect.py`. The extension used `prepare_revision.py`, documented setup-only changes through `amend_extension.py`, and `collect_revision.py freeze/main`. Both main schedules are complete. Re-running their main commands skips completed administration IDs. A new experiment requires a new data directory and dated plan rather than erasing these observations.

Credentials remain in the local ignored, owner-only `.env`. Raw model output is research data, not executable instructions. Changes remain local and uncommitted.
