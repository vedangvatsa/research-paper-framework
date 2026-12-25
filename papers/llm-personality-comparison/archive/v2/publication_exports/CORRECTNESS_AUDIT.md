# Correctness audit

## Result and scope

The independent raw-data audit found no numerical corrections needed to the current comparison. The eighteen-model panel still contains ninety complete mean/SD/count cells, with at least five observations in every domain. This is a computational and source-consistency audit, not independent human peer review or a demonstration that the scores measure human-like personality.

## What was independently checked

- All fifty questionnaire statements, their published sample order, domain assignments, and positive/negative keys against a newly retrieved official IPIP page.
- Both frozen collection manifests and nineteen recorded source/instrument/protocol hash checks.
- Every one of the 495 attempt records, their administration links, retry eligibility, identities, request hashes, and recorded chronology.
- All 390 scheduled main outcomes, with ten slots per main-tested model and no setup contamination.
- All 15,172 numeric item values and 2,378 explicit nulls using a separately written literal reader that does not import the study's recovery or scoring functions.
- The 296 strict-valid and 55 recovered maps. The readers agree; no missing value becomes a numeric response.
- All 1,274 complete domain scores using exact fractions, followed by independent means and sample SDs for all 195 model-domain cells.
- Every displayed mean, SD, and denominator against those calculations, including both the current CSV aliases and the manuscript table.
- The five-observation inclusion rule, the full forty-candidate roster, all 22 exclusions, and coverage sensitivity counts of 26, 18, 13, and 11.
- Per-request token usage against API receipts; dated price valuations, reservations, captured charges, cumulative totals, and account-allowance arithmetic using decimal arithmetic.
- All eight reference URLs and the content/bibliographic details of the official questionnaire/scoring pages and the two cited research studies.

The final PDF check additionally compares each rendered table statistic with its audited source, verifies that the embedded chart's pixels match the current result image, checks reference-link annotations, and confirms that the Desktop PDF matches the repository build. The completed machine-readable report is `results/final_audit/report.json`.

## Corrections and verification improvements

1. The paper now says ten **attempts** per model, rather than implying that every scheduled request returned an answer. The recorded total remains 390 main administration outcomes.
2. Scoring wording now distinguishes the official keyed **sum** from the paper's **sum divided by ten**, which reports the same item information on the 1-5 response metric. No calculation changed.
3. Cross-domain wording now explicitly concerns average keyed-item endorsement, not calibrated quantities of different latent psychological traits. Requested reasoning settings are also distinguished from unobserved provider computation.
4. The original checker reused the production recovery function and checked some exports against other generated exports. The added independent reader and exact-arithmetic audit now reach back to the raw responses and directly check the printed values.
5. A new offline guard rejects conflicting nested answer maps. That edge case was absent from the collected data, so this hardening changes no score, response count, or inclusion decision. Frozen collection source files remain unchanged.

Thirty-two tests pass, including fixtures that deliberately corrupt a comparison mean, duplicate export rows, introduce conflicting answer maps, and confuse nulls with booleans. The independent reader produced zero disagreements with the saved analysis.

## Verified counts and cost records

| Quantity | Verified value |
|---|---:|
| Candidates screened | 40 |
| Models with main attempts | 39 |
| Main administration outcomes | 390 |
| Separate setup administrations | 64 |
| HTTP attempt records | 495 |
| Unique returned generation IDs | 426 |
| Comparison models | 18 |
| Displayed domain cells | 90 |
| Missing displayed cells | 0 |
| OpenRouter account usage at recorded reconciliation | $0.147837985 |
| Remaining key allowance at that reconciliation | $0.352162015 |
| Conservative cumulative ledger | $0.22658041131 |

The account usage and captured response costs differ by $0.0002192902. The exact request responsible remains unidentified; the paper does not assign an invented explanation, and the difference fits within retained unknown-cost reserves. Groq/Cohere valuations use recorded rates and are not verified invoices. No new model inference was purchased for this audit.

## What these checks do not establish

The coverage rule was adopted after seeing the first draft, and the retained sample favors models that supply enough numeric answers. Five observations per domain are not a reliability guarantee. Provider implementations, hidden decoding behavior, construct validity, longitudinal behavior, and independent human review remain outside the verified evidence. The manuscript retains these limits rather than treating a passed code audit as scientific certification.
