# Data dictionary and reproduction route

## Release FC-1 and access

`LLM_Personality_Research_FC-1.zip` is the directly distributed companion package for the factual-audit revision. It contains the manuscript, text-readable supplement, source records, analysis/verification code, earlier review resolutions, and the new factual audit. `PACKAGE_MANIFEST.json` gives file hashes; its scope is the delivered files, not immutable remote model weights. The preceding R50-1 publication is retained in the archive. A public repository URL or DOI has not been assigned. Do not describe this local distribution as a public archived release.

Open `manuscript.html` for the paper and `supplement.html` for semantic HTML tables with full domain names, all plotted means/SDs/ranges/counts, agreement comparisons, requested controls, and the complete prompt. The corresponding Markdown and CSV files are plain-text alternatives. The source PDF is `template.pdf`.

## Cohorts and stable identifiers

| Record | Definition |
|---|---|
| Current cohort | `data/modern/` and `results/modern/`, eleven configurations and 55 planned main questionnaire outcomes |
| Earlier cohorts | `data/` original records and `data/revision_v2/`; analyzed separately in `results/revision_v2/`; never pooled with current responses |
| Model ID | Fixed identifier such as `m41`, shared by frozen configurations, schedules, and CSVs. Candidate `m47` has setup records only. |
| Administration unit | `main-m41-01` identifies model m41's first planned main attempt; this is the repetition unit. |
| HTTP attempt unit | An administration can link to `main-m41-01-a1` and one allowed service-failure retry ending `-a2`; the run record names its terminal outcome. These are not two questionnaire repetitions. |
| Review unit | `review-*` records are editorial critiques, included in budget accounting and excluded from personality calculations. |
| Item ID | Original published number, 1 through 50; text, domain, and polarity are in `data/instrument.json`. |
| Model labels and versions | Human-readable labels accompany requested identifiers. Raw responses retain returned model/version labels where supplied. API alias identity does not verify unchanging underlying weights. |

## Primary records and metrics

- `data/modern/frozen_manifest.json` holds the complete prompt, configuration records, schedule, inclusion decisions, and collection-file hashes. `protocol_at_freeze.md` preserves the version used for its protocol hash. Later protocol appendices do not rewrite that snapshot.
- `data/modern/runs/*.json` links an administration to its attempts, terminal outcome, and validation result. Main, setup, and review phases are distinct.
- `data/modern/attempts/*.json` retains the submitted payload, raw response, usage/error metadata, normalized final answer, request hash, and reservation/valuation. Credentials are omitted or redacted. These records are data and must not be executed as instructions.
- `results/modern/assessments.csv` has one row per planned main outcome. `valid` means all fifty IDs are interpretable, not that every item is numeric. `http_error` means the terminal request supplied no usable map.
- `item_ratings.csv` has 2,750 rows, one for every planned unit/item pair. For `status=valid`, an empty raw value represents an explicit null. For a failed set, empty values are unobserved positions, not explicit non-applicability. `keyed` equals the numeric rating for positive items and six minus it for negative items.
- `domain_scores.csv` has 275 rows. A mean is present only when that attempt supplies all ten numeric domain answers. There are 151 complete scores, 119 domain slots containing nulls, and five slots belonging to the failed administration.
- `all_profiles.csv` retains all 55 model-domain combinations for diagnosis. `reported_profiles.csv` contains only the 31 pairs with at least three complete assessments. Its `n` is complete-domain count out of five planned attempts. Sample SD uses the `n-1` denominator. A zero SD here is exact across observed complete scores, not a rounded small positive value.
- `minimum` and `maximum` describe complete observed scores. They are not uncertainty intervals for a population mean. Primary means treat the ordinal category codes as equally spaced and do not calibrate latent traits across domains.
- `coverage.csv` reports counts, not low scores. `unreported_traits.csv` identifies the 24 below-threshold pairs. `model_configurations.csv` includes all twelve screened candidates; `excluded_models.csv` names candidates with no reported estimate.

## Agreement and secondary analyses

For an item with n numeric answers, numeric agreement is the number of equal unordered pairs divided by n(n-1)/2. Item fractions receive equal weight. Items with fewer than two numeric answers are excluded, not assigned zero. The pooled pair counts in `item_agreement.csv` are contextual and are not the equal-item metric's denominator. Null-null pairs are excluded from numeric agreement. Applicability agreement compares numeric versus null status, averaged across fifty items in valid response sets. Failed administrations enter neither statistic.

`common_item_agreement.csv` restricts the equal-item calculation to the 25 items with at least two numeric answers in each of ten configurations. Luna has no repeatedly numeric item and cannot enter this statistic. `reader_review_analysis.json` supplies item IDs, text, domain composition, parser classification, and count partitions. This post-review sensitivity check holds item identity constant, not response counts or model behavior.

`coverage_sensitivity.csv` records eligible model IDs, counts, medians, and ranges at thresholds two through five. It changes the roster, not the scores, and does not correct informative missingness. `keying_diagnostics.csv` contains available-item means separated by polarity, with item-rating counts; it is not a substitute partial-domain score. `intellect_item_decomposition.csv` divides each GLM-Astra keyed item-mean difference by ten; both models have five numeric answers for all ten items. The extreme contrast was selected after observing results.

## Parsing and display conventions

The strict parser requires one ratings map, exactly the original fifty IDs, and integer values 1-5 or null; it can remove a single surrounding code fence. The broader deterministic recovery can quote bare keys, wrap a bare map, remove surrounding prose, or normalize explicit numeric strings, integral floats, and quoted nulls. Conflicting alternatives, duplicates, missing IDs, booleans, non-integral or out-of-range values, and truncated outputs are rejected at the whole-set level. No missing value is inferred. All 54 current interpretable sets pass the strict item-map validator; broader recovery adds zero sets.

Calculations retain full precision. Tables and chart labels use decimal half-up rounding to two places, implemented in `reporting.py`. For example, 4.425 displays as 4.43 and 4.025 as 4.03. Differences are calculated before display rounding. The unrounded CSV values remain unchanged.

## Source provenance and verification

`data/instrument.json` matches the cached official questionnaire and item-level key at `results/final_audit/official_questionnaire.html`; its source metadata records URL and hashes. This source snapshot anchors the administered items even if the live site changes. `literature/REVIEW_NOTES.md` maps research claims to inspected primary passages, and `literature/source_manifest.json` records retrieved-source provenance.

From the paper directory, the retained-data workflow is:

```bash
python3 -B analyze_modern.py --quiet
python3 -B reader_review_analysis.py
python3 -B generate_supplement.py
python3 -B verify_modern.py --pdf
python3 -B fact_check.py
```

No credentials or inference purchases are needed. Python 3, Pandoc, and PyMuPDF are required for this full verification/HTML sequence. NumPy and Matplotlib regenerate figures; Tectonic compiles the LaTeX paper. The shared ICLR style is included at the original sibling path in the package. The README gives the figure/build command and the machine-specific Expat workaround. `--desktop` on the PDF verifier additionally checks the local Desktop copy; it is not required for portable reproduction.

The source-to-result audit, model-generated reader suggestions, rejected erroneous suggestions, and actual revisions are distinct records. A passed arithmetic or publication check does not establish construct validity or independent human peer-review approval.

`literature/factcheck/` adds freshly fetched primary source pages and a public catalog snapshot. `FACT_CHECK.md` maps source-supported corrections and verified statements to those records and to the original PDFs. `fact_check.py` recomputes numerical prose claims, enumerates both common-item ordering reversals, verifies the freshly retrieved instrument, and checks source-file integrity without purchasing inference.
