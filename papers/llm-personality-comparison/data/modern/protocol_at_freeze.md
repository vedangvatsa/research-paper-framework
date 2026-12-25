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
