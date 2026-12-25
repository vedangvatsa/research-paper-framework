# Protocol for the current-model comparison and expanded paper

## Scope and authorization

The user requested current, recognizable models and a stronger literature review, analysis, and conclusion. The earlier low-cost roster and whole-profile inclusion rule do not adequately answer that request. Both earlier cohorts remain historical evidence. The user authorized up to **$1 total**, including earlier requests, and supplied separate direct OpenAI and Google credentials. The original OpenRouter key limit remains $0.50.

The prior conservative ledger is $0.22658041131. All new experiment and AI-review requests share one additional persistent ledger. The operating ceiling is $0.98, with a $1 authorization ceiling. Direct-provider costs are token-based valuations at recorded rates, not verified invoices. Retain unknown-cost reservations. Preserve model keys outside research artifacts.

## Candidate selection and sample allocation

The planned current-model panel contains twelve configurations across eight developers:

1. GPT-6 Astra
2. GPT-6 Luna
3. GPT-6.1 Sol
4. Claude Sonnet 5.5
5. Gemini 3.8 Flash
6. Gemini 3.5 Flash-Lite
7. Gemini 3.1 Pro Preview
8. GLM 5.3 Prime
9. DeepSeek V4.1 Flash
10. Qwen3.8 Max Prime
11. Grok 4.7
12. MiniMax M3

These are current available product-line representatives, not a claim to sample every flagship or the newest release from every developer. Model metadata and dated prices determine eligibility before main outcomes. Use direct OpenAI for its three configurations, direct Google for its three, and the existing key for the other six. Do not repeat aliases as additional model families.

Plan one setup assessment and **five main attempts per model**. Equal five-attempt allocation gives broader current-model coverage within the explicit budget than ten attempts on fewer families. It supplies modest descriptive variation, not adequate power for universal rankings. If measured setup costs cannot fit the remaining allowance with a 20% margin, document a cost-based reduction before collecting any main outcomes. Never add responses because a score or coverage pattern is inconvenient.

## Administration

Use the exact final original-cohort questionnaire prompt, all fifty published items in their original order, and the same anchors and null option. This asks for AI-assistant self-description rather than human role-play. Do not change the framing to force numeric answers after seeing missingness. Use one fresh user message per attempt, with no prior answers or tools.

Modern models may not expose a temperature control, so leave sampling controls at supported native defaults rather than exclude them. Use the minimum supported reasoning setting where documented, and a bounded output cap sufficient for the complete rating map plus mandatory reasoning. Every actual setting is recorded. Differences in model-specific controls remain confounded with the model configuration.

Response formats may use native JSON controls after setup compatibility checks. The prompt and permitted values remain identical. Record any format/control repair before the main configuration freeze. Preserve failed setup requests. Setup outcomes do not enter main trait estimates.

## Coverage and analysis

Retain the current-model roster regardless of numeric personality scores. Assess eligibility **per trait**, not by requiring an entire five-trait profile. Report a mean and sample SD only with at least three complete domain observations among the five attempts. A complete domain still requires numeric answers to all ten official items. Do not average partial domains, impute neutral values, or change the published polarity key.

Use trait-specific comparison figures and a separate coverage table, so a model is not silently discarded when a human-oriented domain is inapplicable. Zero in a coverage table means zero scorable assessments, never a zero personality score. Show no fabricated score for an unavailable trait. A model with no scorable traits remains an explicit assessment outcome.

Primary outputs are domain means, sample SDs, observed ranges, and valid counts. Deeper descriptive analyses include within-model item agreement across repeat pairs, missingness by domain/item, positive- versus negative-keyed response patterns, and model contrasts only on jointly observed domains. All are conditional on the prompt, controls, and numeric coverage. Do not treat items or repeated calls as independent new models, use a single overall personality rank, or claim latent human personality.

Model-specific uncertainty summaries describe variation among repeated responses under these conditions. With only five attempts, they cannot establish long-term reliability or population-level differences. Any resampling must use questionnaire administrations, retain missingness structure, and report its conditional scope. Historical and current cohorts are not pooled as equivalent repetitions because generation controls and model coverage differ.

## Failure handling and stopping

Reserve a conservative maximum request amount before sending. Limit concurrent paid requests with a shared process/file lock. Use at most one retry for a transport failure or retryable HTTP status, honoring Retry-After; never rotate keys to bypass limits. Retain raw responses, usage, errors, IDs, and both request/analysis hashes. A resumed completed unit must not be sent again. Stop on insufficient funds or invalid authentication, and preserve incomplete attempts rather than assume they were free.

## Literature and review

Use a documented narrative source review of the closest research on default questionnaire profiles, psychometric reliability and validity, prompt/option sensitivity, and role-play/behavioral alternatives. Read the relevant methods and results, distinguish publications from preprints, and link every substantive literature claim to a verified source. Do not describe the search as systematic or exhaustive.

Use a bounded external-model critique to identify weaknesses in the draft, and a final critique after revision if the allowance permits. Such critiques are aids, not human peer review or acceptance certification. Model-review calls remain outside the personality dataset and inside the monetary ledger. Keep provider access details, exact collection times, and routine execution logs out of the manuscript as requested.

## Setup findings and technical corrections

Eleven candidates returned complete, parseable setup responses. Gemini 3.1 Pro returned explicit RESOURCE_EXHAUSTED errors stating a zero free-tier request and input-token quota. It has no generation access through the supplied key and receives no further attempts. Preserve both rejected setup records. Their token-based budget valuation is zero because no generation was admitted or usage returned; retain the original envelopes and a separate reconciliation adjustment rather than rewrite the receipts. This is not a verified-invoice claim. Other uncertain failures retain their reservations.

The first Google retry handler inspected HTTP Retry-After only. The zero-quota error also supplied a structured RetryInfo field; handling was extended before the main round to respect it. No credential rotation is used. The main roster therefore contains eleven configurations, with five attempts each, if the measured setup forecast fits the cumulative allowance.

The native OpenAI Responses interface can return commentary and final-answer messages separately. The adapter now scores only the explicit final-answer phase when present and counts usage from the entire response. The correction was verified during setup and does not discard billed commentary tokens.

## Collection pause and accounting reconciliation

During the fourth block, the conservative key-specific reservation gate paused one not-yet-sent request while other requests were in flight. After they completed, account usage reconciled exactly to the earlier account readback plus all new captured receipts. Remaining scheduled units resume sequentially using that confirmed historical usage for the key-specific gate. The global conservative ledger, $1 authorization, prompts, models, generation settings, scoring, and five-attempt sample stay fixed. This releases no unknown new-generation charges and does not resend completed units. The account evidence and the execution adjustment are recorded separately in `data/modern/key_budget_reconciliation.json`.

The final Astra request also encountered the unreconciled historical-reservation ceiling before transmission. The same exact account equality permits the resolved historical key reserve to be replaced by confirmed historical usage in the global baseline. Historical direct-provider valuations and all uncertain new requests remain reserved. This accounting refinement releases $0.03835083881 of resolved historical uncertainty; it neither increases the $1 authorization nor changes any model request. The full evidence and both baseline values are retained in the reconciliation record.

## Post-collection revision and final evidence audit

Recorded after main collection on 2026-10-05 UTC. All 55 scheduled main units are complete, with 54 interpretable response sets and one terminal service failure. Main collection was not extended in response to personality scores, nulls, or critique. The frozen protocol snapshot remains unchanged. The richer item explanations and coverage-threshold comparisons are descriptive/exploratory analyses, not preregistered confirmatory hypotheses.

The initial and expanded automated critiques identified insufficient literature positioning, score-by-score narration, complete-case selection, and an indirect conclusion. Revisions compare the closest studies' actual instruments and prompting designs, add matched positive/reverse-keyed item summaries, state the conditional target quantity, and answer all three research questions. A proposed partial-score alternative was not adopted because it changes the published domain item set; available-item diagnostics remain explicitly separate from domain estimates. No new inference data were needed for these revisions.

| Claim or question | Final evidence | Status and scope |
|---|---|---|
| Q1. Profiles expressed under the fixed instruction | `reported_profiles.csv`, `domain_summary.csv`, the two figures, and independent rational scoring | Supported descriptively for 31 eligible pairs. Shared cross-domain ordering applies to the three complete profiles, not the eleven-model roster as a whole. |
| Q1a. Item-level content of a model contrast | `intellect_item_decomposition.csv`; matched `keying_diagnostics.csv` entries | The GLM-Astra gap is 0.72; five specified item contributions sum to 0.56 (77.8%). Arithmetic explanation, not a mechanism or intelligence comparison. |
| Q2. Within-procedure variation | `item_agreement.csv`, per-domain SDs/ranges, and independent pair-count reconstruction | Numeric agreement ranges from 43.0% to 99.1% on model-specific item sets. Not chance-corrected, longitudinal, or prompt-perturbation reliability. |
| Q2a. Boundary concentration | Complete domain records and `domain_summary.csv` | Nine of 32 scores contributing to eligible Emotional Stability profiles equal five. Zero observed variation cannot establish zero underlying variation. |
| Q3. Answerability limits comparison | `coverage.csv`, `item_missingness.csv`, and the full candidate roster | 2,035 numeric ratings and 665 nulls; only 31/55 pairs qualify. Luna has no eligible trait. Structural non-applicability is not assigned a counterfactual numeric score. |
| Q3a. Threshold dependence | `coverage_sensitivity.csv`, including eligible model IDs | Agreeableness and Conscientiousness ranges change with eligibility; some other ranges persist. No claim that the main cutoff removes selection bias. |
| Reproduction and provenance | `results/modern/verification.json`; raw attempts, configuration and source hashes | Independent reader/key/score, secondary-statistic, request-history, printed-table, image, link, and Desktop-copy checks pass. Computational consistency is separate from validity. |
| Resource constraint | `results/modern/budget_verification.json` | $0.82372948881 conservative / $0.78537865 reconciled cumulative valuation, both below $1. Unknown new-call reserves retained; direct invoices unverified. |

The narrative literature selection and source passages are recorded in `literature/REVIEW_NOTES.md`. It is not exhaustive and does not certify novelty. The A-J perspectives and all Section 0 methodological checks are recorded in `DRAFT_REVIEW.md`. Independent human peer review, temporal stability, wording/order robustness, construct validity, and downstream usefulness remain unresolved; the manuscript does not claim those results.

## Fifty-perspective reader revision, 2026-10-06

The user requested fifty distinct reader perspectives and corrections. The pre-review manuscript, figures, primary profiles, and verification were snapshotted in `archive/v3_pre_reader50/`. Fifty named lenses were evaluated in ten bounded five-lens calls and then checked against sources and retained data. These are simulated perspectives, not fifty independent people. Dispositions, rejected incorrect suggestions, and remaining scope limits appear in `READER_REVIEW_50.md`.

No main observation, prompt, model configuration, scoring key, or eligibility rule changed. The primary profile CSV is unchanged. Display rounding now follows decimal half-up throughout. A new explicitly exploratory check compares conditional numeric agreement on the intersection of repeatedly answered items across the ten configurations with any repeated numeric evidence. It retains 25 items, yields 44.3%-100% agreement, and changes the ordering of the two Gemini configurations. Its selected item/domain support and unequal repeat counts remain explicit.

The revision adds exact administration and parsing definitions, coded-category assumptions, count reconciliation, text-readable supplementary tables, a data dictionary, and direct distribution of companion package R50-1. A public persistent identifier and independent human review are not claimed. The revised monetary record includes all ten new review calls: $0.83906886381 conservative or $0.800718025 account-reconciled cumulative valuation, below the unchanged $1 authorization.

## Subsequent factual audit, FC-1

On 2026-10-06, the user requested a factual-error audit. The R50-1 publication was preserved in `archive/v4_pre_factcheck/`. Primary research methods/results and publication metadata were reread, official IPIP pages and public model metadata were refreshed, and empirical claims were recomputed from retained responses. No inference calls or questionnaire observations were added.

The primary scores and inclusion decisions required no correction. Exhaustive comparison of the ten common-support configurations reveals two strict pairwise ordering reversals, both involving Gemini 3.8 Flash. The prose now reports that total rather than mentioning only the earlier example. Other edits clarify source-specific methods and distinguish submitted interface controls/study access from unverified backend or global-availability claims. Current materials use version FC-1; the previous reader review remains a historical record. Details, source passages, and evidence limits are in `FACT_CHECK.md`.
