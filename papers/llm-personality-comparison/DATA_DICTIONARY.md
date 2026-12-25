# Data dictionary, ALL-9

## Scope and identity

The paper analyzes five completed main-data batches under the same final IPIP-50 prompt: `data/`, `data/revision_v2/`, `data/modern/`, `data/frontier/`, and `data/affordable_additions/`. It keeps 55 distinct requested configurations separate. The Step cap-repair directories have setup records only. The later A/B/C pilot in `data/completion_pilot/` is a separate unfinished experiment.

`model_id` identifies a screened model product (m01-m58). `main-m41-01` is a planned questionnaire administration, not a single HTTP request. An allowed service-error retry may belong to the same administration. A run links its attempt chain and terminal outcome. Earlier chains use `attempt_ids`/`terminal_attempt_id`, newer ones `attempt_units`/`terminal_unit`. Setup and editorial calls are outside main questionnaire results.

## Corrected primary exports

All files below are in `results/overall/`.

| File | Meaning |
|---|---|
| `administrations.csv` | 460 planned main slots, with 422 usable outcomes and 38 excluded outcomes |
| `item_ratings.csv` | 23,000 scheduled unit/item positions; raw and reverse-keyed values when supplied in an accepted map |
| `domain_scores.csv` | 2,300 scheduled unit/domain slots; 1,481 complete numeric scores |
| `all_profiles.csv` | All 275 configuration/domain combinations, including below-threshold diagnostic values |
| `reported_profiles.csv` | 178 eligible estimates, with mean, sample SD, observed min/max, n, planned count, and strict-reader comparison |
| `coverage.csv` | All 55 tested configurations, including eight with no eligible trait |
| `candidates.csv` | All 58 initially screened identities; three were setup-only in the original comparison |
| `model_configurations.csv` / `model_settings.json` | Requested identities and controls, with source batch and full metadata |
| `unreported_traits.csv` | 97 configuration/domain pairs below the reporting threshold |
| `domain_summary.csv` | Equal-model medians/quartiles/ranges, median within-model SD, and assessment-level ceiling counts |
| `costs.csv` | Original comparison's 603 setup/main/retry/editorial request records, excluding the later pilot |

The 422 usable maps contain **17,940 numeric ratings and 3,160 explicit nulls**. The 38 unusable outcomes contribute **1,900 unobserved positions**, not additional nulls. The domain-slot partition is **1,481 complete + 629 null-containing + 190 unusable-response = 2,300**. Eligible profiles use **1,377** complete scores; **104** complete scores fall below their reporting threshold.

A domain score requires all ten numeric items. Positive-keyed items retain their value; negative-keyed items contribute six minus the value; the domain mean divides the sum by ten. Eligibility is `n >= max(3, ceil(planned/2))`, or 5/10, 3/5, or 3/3. Five of ten is half, not a majority. This trait-wise rule was chosen retrospectively. Sample SD uses n-1. Observed ranges are not confidence intervals, and coded means do not calibrate latent psychological distances.

Reported means condition on fully numeric domain occasions. A complete profile means all five domain estimates satisfy eligibility, not that every scheduled response was numeric. The 22 complete profiles are 40% of the 55 tested configurations. Hypothetical completion bounds instead average over every planned item position; they are not intervals around the conditional reported mean or estimates of hidden true answers.

## Format recovery and the response-count correction

The frozen strict parser and earlier format-recovery modules remain unchanged. They handle the original specified JSON form and the previously documented normalization of bare keys/maps, numeric strings, integral floats, and quoted nulls. They reject missing/duplicate IDs, ambiguous alternatives, booleans, invalid values, and nonfinal outputs.

ALL-4 adds a narrow offline rule for one omitted final closing brace of a bare item map with a normal stop finish, exactly fifty unique original quoted item IDs, and fifty complete canonical 1-5/null values. It accepts no extra prose, nested alternatives, missing values, partial strings, or token-limited output. `closing_brace_reader.py` independently reads the fifty original tokens without adding a brace or a value. `verify_response_repair.py` confirms the original text and 22,900 unrelated exported item positions are unchanged.

Only `main-m26-05` and `main-m26-08` qualify for this correction. Their 100 ratings were already explicit in the saved replies. Usable maps increase from 420 to 422; format-recovered maps from 55 to 57; reported estimates from 173 to 178; complete profiles from 21 to 22. Strict-only eligibility remains 157. Full before/after records and all forty original exclusion traces are preserved. No raw record or missing rating was overwritten.

Displayed values use decimal half-up rounding. Differences are calculated before rounding. Polarity medians retain exact fractions before float serialization to avoid binary midpoint artifacts. A displayed zero SD is not generally proof of exact equality; named constant cases were checked before rounding.

## Agreement and deeper analyses

Numeric agreement averages equal unordered-pair fractions across items rated numerically at least twice. It excludes nulls and failed maps. Applicability agreement instead compares numeric versus null status in usable maps. Neither is chance-corrected. There are 53 configurations with numeric-repeat support; Luna has none and Llama 3.1 8B has only one usable map.

The shared support contains fourteen items (six I, three E, three C, two A, no ES). Its 1,378 model pairs have 186 strict ordering reversals relative to each model's own support. All 22 complete-profile models separately have repeat support on all fifty items. Their numeric agreement ranges from 25.5% to 96.7%.

`results/overall/deep/` contains:

- `three_score_subsets.csv`: exhaustive three-complete-score subsets for all 178 eligible estimates.
- `pair_stability.csv`: all 1,930 within-setting model/domain pairs, with greater/tied/lower counts. Stability rates exclude tied full means and pairs with only one subset for either model. Tied subset pairs remain in the denominator and do not retain a strict order. Frequencies reuse observations and are not confidence levels or fresh replications.
- `ordinal_profiles.csv`: 66 A/C/I-versus-E empirical CDF contrasts among 22 complete-profile models using fully numeric occasions. Eighteen models satisfy all three first-order dominance criteria. This concerns keyed categories, not latent trait calibration.
- `completion_bounds.csv`: all 275 domains, using accepted known values and bounding every unknown position by 1 and 5 over all planned slots. Unusable maps are treated as unobserved, even if partial text exists. These are hypothetical limits, not imputed answers.
- `bounded_directions.csv`: 26 configurations have all three directions guaranteed under that coding, including nine without complete eligible profiles.
- `polarity_models.csv` and `polarity_summary.csv`: 110 model/domain orientation comparisons and equal-model summaries. The median paired difference is not the difference of marginal medians. Content and wording orientation are confounded.
- `verification.json`: independent raw-response/rational reconstruction and hashes of all checked CSVs.

`coverage_sensitivity.csv` preserves model rosters at 40/50/60/80/100% completeness, always with a three-score floor. `joint_complete_profiles.csv` restricts estimates to fully numeric fifty-item occasions; it retains the same 22 models and 20-model direction pattern. `item_missingness.csv` counts explicit nulls across 422 usable maps, with response weighting rather than equal model weighting.

## Publication and unfinished pilot

Follow the README reproduction commands. The current verifiers, correction audit, sentence map, fourteen supplement tables, PDF checks, and package hashes have explicit scopes. `PACKAGE_MANIFEST.json` and the publication folder's `EXPORT_MANIFEST.json` document copies. All current copies show the author name above linked `veda.ng`. Historical archives retain their own text and results.

The unfinished pilot has 43 of 45 main slots recorded (42 valid, one network failure), seven setup administrations, and one main retry, making 51 request records. Two Step slots remain unsent after authentication stopped working. Its conservative additional ledger is $0.285703614425, giving about $1.228027269035 cumulative under the later additional-dollar authorization. Unknown costs remain reserved. No final pilot effects are included in the paper.

`results/factcheck_all5/sources.json` records fresh source/extract, instrument, and bibliography checks. `provenance.json` records the historical ALL-4 export and requested/returned model-label audit. `pilot_integrity.json` independently verifies the retained partial pilot and conservative ledger. These reports have distinct scopes; none asserts behavioral or latent-trait validity. `PUBLICATION_FACTCHECK.md` records content-reading decisions separately from automatic checks.

`results/overall/copyedit_review.json` records the ALL-6/ALL-7 manuscript hashes, prose/caption word counts by section, content-conservation checks, and completed source-scope reading. It is an editorial record, not a new statistical analysis. `COPYEDIT_NOTES.md` explains the counting rule and changes.

## Request provenance and current review

`results/overall/request_provenance.csv` has one row per main-tested configuration. `main_administrations` counts scheduled questionnaire slots; `request_records` includes every retained record in their permitted retry chains. `provider_constraints` contains the submitted provider inclusion/order, fallback, and parameter-support fields, or JSON null for direct APIs. Full raw requests also retain price caps. `returned_provider_counts` counts only explicit returned provider labels; `provider_field_missing` counts records without that field and is not inferred from a requested tag. `requested_service_tier` says “Not requested” when absent from the payload. First/last UTC fields normalize recorded client request-start times, not server execution times. Setup and separate pilot records are excluded.

`request_provenance_summary.json` records source hashes and aggregate metadata; `request_provenance_verification.json` records independent reconstruction. `multi_review.json` binds the ALL-8 five-perspective reading to its manuscript and metadata hashes. `abstract_edit.json` records the ALL-9 abstract-only change and verifies the unchanged body. The earlier copyedit record remains historical. These additions disclose provenance without adding personality observations or changing existing numerical analyses.
