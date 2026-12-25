# Data dictionary and reproduction route, ALL-3

## Scope and identities

The current paper integrates five completed main-data batches under the same final assistant-self prompt and instrument. It keeps each of the 55 distinct requested model configurations separate. Three, five, or ten repeat slots belong to that configuration; they are not independent new model samples. `results/overall/` is canonical for this completed comparison. The unfinished instruction pilot in `data/completion_pilot/` is separate. Top-level aliases are documented and hashed in `results/current_manifest.json`.

| Record | Definition |
|---|---|
| Main-data directories | `data/`, `data/revision_v2/`, `data/modern/`, `data/frontier/`, `data/affordable_additions/` |
| Setup-only repair directories | `data/step_followup/`, `data/step_8192/`; both refer to the same m55 candidate |
| Model ID | Fixed m01 through m58 identities; m37, m47, m55 have no main slots |
| Administration unit | For example `main-m41-01`, one planned main repetition |
| HTTP attempt | A request or allowed service-failure retry, linked from the administration record; not another repetition |
| Terminal response | Last attempt in the recorded run chain; its raw values determine that repetition's outcome |
| Review request | Earlier editorial inference, included in budget but excluded from personality analysis |
| Item ID | Published IPIP sample number 1-50, with text/domain/polarity in `data/instrument.json` |
| Requested model identity | Catalog/interface identifier, not cryptographic evidence of immutable weights or actual backend computation |

## Primary exports in results/overall/

| File | Rows / meaning |
|---|---|
| `administrations.csv` | 460 main repetitions, model IDs, statuses, numeric/null counts, format recovery, and source-attempt path |
| `item_ratings.csv` | 23,000 scheduled unit/item positions; `raw` and `keyed` numeric values when supplied |
| `domain_scores.csv` | 2,300 scheduled unit/domain positions; 1,471 complete scores plus strict-parser-only alternatives |
| `all_profiles.csv` | All 275 configuration/domain combinations, including diagnostic below-threshold cells |
| `reported_profiles.csv` | 173 eligible pairs; mean, sample SD, minimum, maximum, complete n, planned count, minimum n, recovery sensitivity, and ceiling count |
| `coverage.csv` | Every one of the 55 tested configurations, including nine with no eligible domain; complete-domain counts are not trait scores |
| `candidates.csv` | 58 screened candidate identities and main-test status |
| `model_configurations.csv` | All 55 submitted identifiers, repeat counts, caps, temperature, reasoning/JSON requests, and source batch |
| `model_settings.json` | Full configuration records, including service and catalog provenance |
| `excluded_models.csv` | Only the three setup-only candidates; a main-tested model with no score remains in the study |
| `unreported_traits.csv` | 102 main-tested configuration/domain cells below their threshold |
| `domain_summary.csv` | Equal-model medians, inclusive-interpolated quartiles, mean ranges, median within-model SD, and assessment-weighted ceiling counts |
| `setting_summary.csv` | Same model-mean summaries stratified by planned repeat count; settings and models are confounded |
| `costs.csv` | All 603 retained HTTP request records, including setup, retries, and reviews, counted exactly once |

## Missingness and estimand

For `status=valid`, an empty raw value is an explicit `null` from the model. For any other status it is an unobserved position, not a non-applicable mark. The 420 usable maps contain 17,840 numeric and 3,160 null positions. The forty unusable outcomes account for 2,000 unobserved item positions. A domain mean requires all ten numeric items. Positive-keyed contributions retain the value; negative-keyed contributions equal six minus the value; the mean divides their sum by ten.

The 2,300 scheduled domain slots divide into 1,471 complete scores, 629 usable-map slots containing at least one null, and 200 unusable-map slots. Of complete scores, 1,349 contribute to the 173 reported model-domain estimates and 122 fall below eligibility. Reported means estimate the average among complete numeric domain responses, conditional on this procedure, rather than filling unobserved responses.

Eligibility is `n >= max(3, ceil(planned/2))`. It is five of ten, three of five, or three of three; five of ten is not a majority. The unified trait-wise rule was selected retrospectively. Complete profile means five eligible domain estimates; it does not by definition imply the same occasions supplied all five. `joint_complete_profiles.csv` separately restricts analysis to entirely numeric fifty-item maps and retains the same 21 configurations and 20-model ordering pattern.

Sample SD uses n-1. Observed min/max are not confidence intervals. Means treat category steps as equally spaced and do not calibrate psychological distances across traits. Display uses decimal half-up rounding; calculate differences before rounding. Unrounded CSVs remain authoritative. A displayed 0.00 is not in general proof of exact equality, although the named Sonnet/Opus/Maverick cases have exactly zero observed SD.

## Agreement and sensitivity

- `item_agreement.csv` gives the fraction of equal unordered numeric response pairs per item, averaged equally over items rated numerically at least twice. Item IDs and item counts show each model's support. Pair counts are dependent and no chance correction is made. Applicability agreement separately compares numeric/null status over fifty items in usable maps. Failed attempts enter neither metric.
- `common_item_agreement.csv` uses fourteen shared items across 53 configurations. Luna has no repeated numeric item; Llama 3.1 8B has one usable map. `details.json` records the exact intersection and all 186 strict ordering reversals among 1,378 model pairs. Ties are excluded. The intersection contains six I, three E, three C, two A, and no ES items.
- All 21 complete-profile configurations share repeated numeric support on all fifty items. Their agreement range is a separate matched-content description, not the fourteen-item comparison.
- `coverage_sensitivity.csv` gives rosters, counts, medians, and ranges for required fractions 40%, 50%, 60%, 80%, and 100%, always with a three-score floor. It changes eligibility, not any underlying rating.
- `item_missingness.csv` counts explicit nulls for each of fifty statements across 420 usable maps. These are response-weighted counts; model-level means elsewhere receive equal model weight.
- `keying_diagnostics.csv` separates positive- and negative-keyed item means within entirely numeric responses for the complete-profile subset. It is exploratory, not a partial-domain replacement score.

## Parsing and provenance

The strict parser accepts a single explicit fifty-item ratings map with integer values 1-5 or null, allowing removal of one surrounding code fence. Deterministic recovery can repair wrappers, bare numeric keys, numeric strings, integral floats, or quoted nulls. Conflicting alternatives, duplicate/missing IDs, booleans, invalid values, and truncated maps are rejected. Recovery adds 55 interpretable maps and preserves explicitly supplied item/value assignments. An independent literal reader reconstructs the same values without using the production recovery function. Strict-only eligibility gives 157 pairs versus 173 after recovery.

Every main administration links to a terminal source-attempt file. Legacy runs use `attempt_ids` and `terminal_attempt_id`; recent ones use `attempt_units` and `terminal_unit`. Frozen hashes use `file_sha256` or `hashes`; protocol hashes refer to `protocol_at_freeze.md` snapshots. Follow-up admission records precede the associated main observations. Some admitted-roster/schedule manifests were assembled as collection proceeded; they are not a registered global preregistration.

The overall ledger retains unknown reservations and applies only documented zero-generation quota adjustments. Direct-service token valuations and reservations are not verified invoices. Candidate/setup exclusions are separate from main coverage; repeating a Step setup with a larger cap does not add another model identity.

## Deeper analyses and participation

`test_participation.csv` includes all 58 screened identities. All 55 main-tested configurations have verified full fifty-item requests, ten items per domain, all planned slots accounted for, and every item/domain processed. There are 500 main HTTP records including retries for 460 main slots. Three candidates have setup only. Only 21 main-tested configurations yield all five eligible estimates; only 53 have numeric-repeat agreement. These are different outcomes, not interchangeable meanings of passing a test. No behavioral, human-role, interview, other-instrument, or temporal experiment was administered.

`results/overall/deep/` contains the following exploratory analyses.

- `three_score_subsets.csv` describes every eligible pair's exhaustive three-complete-score subset distribution. `pair_stability.csv` contains all 1,799 within-setting model-domain comparisons, with strict greater/tied/lower counts and full-mean direction preservation. Cartesian subset pairs retain multiplicity and reuse observations. `stability_summary.csv` reports thresholds 80/90/95/100%. Evaluable rates exclude tied full means and any pair where either model has only one subset. None of these rates is a confidence level or new independent experimental replication.
- `ordinal_profiles.csv` compares A/C/I keyed empirical CDFs with E in joint-complete responses. Nonnegative CDF margins at cuts 1-4 with at least one positive margin establish a higher average under every strictly increasing recoding of keyed categories, within those observed responses. Eighteen of 21 configurations meet all three directions. This is separate from calibration of latent traits.
- `completion_bounds.csv` retains all 275 domains with known sums, known counts, explicit nulls, failed positions, and lower/upper means over all planned item positions. Unknown values are bounded by 1 and 5. These are hypothetical numerical completions, not imputation. `bounded_directions.csv` checks each trait's lower bound against E's upper bound. Twenty-six configurations pass all three directions, nine outside the complete-profile set. Not guaranteed does not imply a reverse direction.
- `polarity_models.csv` has 105 joint-complete model/domain positive and reversed-negative means and their paired differences. `polarity_summary.csv` gives equal-model medians. The median of within-model differences is not the difference of marginal medians. Content and wording orientation remain confounded.
- `verification.json` records independent raw-response reconstruction, rational subset averages, frequency-product pair enumeration, survival-function ordinal checks, and position-by-position bounds. It hashes the verified CSVs so later supplement checks can reject stale data.

## Reproduction and supporting evidence

Follow the current README commands. `verify_overall.py` uses a separately transcribed key, rational arithmetic, and raw responses to verify scores and support analyses, then checks the supplement and optional PDF. `audit_overall_records.py` checks request history, frozen files, admissions, and cumulative accounting. `audit_overall_paper.py` checks prose numbers and primary-source integrity, preserving a manuscript-hash-locked sentence reading in `sentence_review.json` and `SENTENCE_AUDIT.md`.

`literature/REVIEW_NOTES.md`, `literature/sources/`, and `literature/factcheck/` retain the inspected primary literature and metadata. `planning/overall/` contains the Artificial Analysis snapshots and model-coverage planning. `supplement_tables.json` holds exact HTML table values; independent checks compare them with scores, actual requests, and scoped table headers. There is no browser-level accessibility certification.

The directly distributed ALL-3 package has file hashes and an offline reproduction test, including the deeper analysis, reader-facing example table, and exact regenerated CSVs/HTML. Formal sensitivity definitions remain in the supplement. Earlier papers, reviews, and packages remain historical artifacts, not independent human reviews of this revision. No public DOI or persistent repository identifier has been assigned.

## Ongoing instruction pilot and cost scope

`data/completion_pilot/` contains the prospectively specified A/B/C instruction pilot for five candidate identities. Its original candidates, failed setups, provider-repair amendment, authorization, final frozen schedule, and request records are retained. All three formerly setup-only candidates passed new setup checks. The planned main schedule is 45 administrations; 43 are recorded, including one network failure, and two Step slots remain unsent. The current key returns HTTP 401. Unsent slots are not attempts, failures are not erased, and prior unknown-outcome calls are not replayed.

`results/completion_pilot/progress.json` records 51 generation-request records (44 main HTTP records including one retry, plus seven setups), $0.285703614425 in additional conservative expenditure, and approximately $1.228027269035 cumulative expenditure. The additional authorization is $1 above the original baseline, not a reset to zero. The paper's original-comparison cost file has 603 records and excludes this pilot. No final pilot score effect, completion-rate effect, or completed-replication claim is made yet.
