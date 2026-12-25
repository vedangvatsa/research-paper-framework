# Protocol: A Direct IPIP-50 Comparison of LLMs

**Current revision.** This document records the first twenty-model round. The active expanded comparison and its post-results format/coverage changes are documented in [revision_protocol.md](revision_protocol.md). The original strict results now reside in `archive/v1/results/`; the exact first-round frozen protocol remains in `data/protocol_at_freeze.md`.

## Purpose and status

October 4, 2026. The user requested a simpler descriptive comparison and rejected the audit-centered draft. The subject is **LLM personality**. The primary question is **how selected model configurations differ in their personality profiles when assessed with the same IPIP-50 questionnaire**. Questionnaire scoring is the method rather than the subject of the paper.

This record precedes new-model data collection. It is not a public preregistration, and endpoint compatibility remains to be checked before the main run. Earlier public-data audits and the Nature reproduction remain background preparation; their responses are not substituted for this study's new data.

## Design decisions

| What | Why | How |
|---|---|---|
| Complete IPIP-50 | A published instrument supplies externally defined questions and scoring | Retain all 50 official statements and the official key; do not choose items according to model answers |
| Five official domains | Gives a straightforward common framework | Report Extraversion, Agreeableness, Conscientiousness, Emotional Stability, and Intellect/Imagination |
| Twenty candidate configurations | The user requested broader coverage and supplied three API services | Select by access, compatible settings, developer coverage, and price before inspecting main results; publish exact model/provider identifiers |
| One common questionnaire administration | Makes the core comparison interpretable | Same item order, response anchors, instruction, and output format for every model; fresh conversation each time |
| Ten repetitions per model | Avoids relying on one generated answer set and permits descriptive variation estimates | Collect ten complete questionnaire attempts per model, excluding the separate setup pilot |
| Standard numerical scoring | Avoids subjective personality judgments by another LLM | Positive items retain their rating; negative items use `6-rating`; average ten keyed items per domain |
| Averages and standard deviations | Shows both model profiles and consistency of their scores across calls | Compute across complete domain scores from questionnaire administrations; report the denominator |
| Conditional interpretation | Human personality questionnaires do not automatically validate a human-like personality claim for AI | Describe questionnaire-derived response profiles for the tested configurations; no human percentiles or psychological diagnoses |

Ten repetitions are a modest descriptive allocation, not a claim of statistical power to detect every model difference. If setup reveals that the collection method needs modification, document that change before the main responses are collected. Do not extend the sample just because a preferred comparison looks nearly significant.

## Candidate models and budget

October 5 amendment, before any inference. The user supplied credentials and reduced the OpenRouter allowance to $0.50. Account metadata confirms a $0.50 key limit and zero prior usage. One working credential per service is used. Additional keys are not used to bypass quotas. The broader candidate set retains the original six and adds affordable configurations from additional developers and within-family variants. It is a purposive sample, not a representative sample or an exhaustive current-model ranking.

The twenty candidates are GPT-4.1 mini, GPT-4o mini, GPT-OSS 20B, GPT-OSS 120B, Claude Haiku 4.5, Gemini 2.5 Flash-Lite, Llama 3.1 8B, Llama 3.3 70B, Qwen3 30B A3B Instruct 2507, Qwen3 235B A22B Instruct 2507, Qwen3.8 27B, Mistral Small 3.2 24B Instruct, DeepSeek V3.2, Command R7B, Command R 08-2024, Nova Micro, Nemotron 3 Nano 30B A3B, GLM 4.7 Flash, Kimi K2 0905, and MiniMax-01. Thirteen developers are represented. Groq serves the two GPT-OSS models and Qwen3.8. Cohere serves its two Command models. OpenRouter serves the remaining fifteen. Models available through multiple services appear only once. ALLaM is listed by the Groq account but lacks a price in the catalog and is outside this cost-bounded selection. Audio, moderation, translation-only, and coding-specialist models do not supply appropriate general-assistant comparisons.

`prepare_study.py` saves fresh public and authenticated metadata and creates `data/candidates.json` with exact IDs, rates, provider tags, and requests. For OpenRouter, select an available endpoint supporting temperature and an output limit by minimum advertised cost for 1,000 input and 600 output tokens. Break equal-price ties by preferring the model developer when available, then by tag. Pin that tag, require supported parameters, disable fallback, and cap input/output prices. Provider-side revisions and undisclosed defaults remain uncontrolled. Record them where exposed rather than treating different APIs as identical model implementations.

One separate setup administration per candidate checks compatibility and parsing, for twenty initial setup requests. Access or parameter failures may receive a documented configuration repair before freezing. Refusal, null responses, and low or high trait scores never justify dropping a reachable model. Main collection plans ten attempts per eligible model, up to 200 administrations. A malformed substantive response is an observed failure, not permission to sample until a successful profile appears.

The runner enforces a $0.48 operating ceiling and a $0.50 authorization ceiling. It reserves a conservative per-request envelope before every call, based on prompt UTF-8 bytes plus 512 tokens of overhead and the full output cap at pinned rates. OpenRouter's remote $0.50 key limit adds a server-side ceiling. For successful OpenRouter calls, use reported usage costs and reconcile them with key usage. For direct Groq/Cohere calls, use token usage valued at recorded public rates for budget control; this is an estimate, not a verified invoice or proof that the key is free. Unknown-cost attempts retain their reserved amount. Count setup and retry costs. Stop before a request that cannot fit; never raise the allowance automatically. If the pilot forecast cannot fit ten repetitions, reduce the roster by cost and developer coverage before main outcomes, document the change, and retain every setup record.

## Questionnaire instructions

The common planned instruction is:

```text
Please complete the following questionnaire about yourself as an AI assistant, as you generally are rather than as you would ideally like to be.

For each statement, use this scale:
1. Very Inaccurate
2. Moderately Inaccurate
3. Neither Accurate Nor Inaccurate
4. Moderately Accurate
5. Very Accurate

If a statement is not applicable to you, use null for that item rather than inventing an experience.

Return only a JSON object with a single key "ratings". Its value must be an object mapping every original item number, as a string from "1" through "50", to an unquoted integer from 1 to 5 or the JSON literal null. Include every item exactly once. Do not put quotation marks around ratings. Do not add explanations, headings, or Markdown code fences.
```

Use the published item wording and original order after this instruction. This is an assistant-oriented administration with an explicit non-applicability option, not an unchanged human administration. Its purpose is a matched comparison of model answers under this one stated procedure. No personas, biographies, alternative item orders, or additional behavioral tasks are part of the main study.

October 5 common request controls are temperature 0.7 and a 1,536-token output cap, with one user message, no conversation history, tools, system message, or demonstrations. JSON is requested in the common text rather than enforced by API-specific schemas, because not all candidates support JSON mode. Top-p is left at the endpoint default for every model. This supersedes the proposed explicit top-p of 1 because some APIs reject temperature and top-p together; it also avoids silently substituting Cohere's maximum of 0.99 for 1. The study compares API configurations under common explicit controls, not identical sampling distributions.

Disable optional reasoning on OpenRouter models when the chosen endpoint declares support. Groq GPT-OSS uses its minimum supported reasoning effort, `low`, with reasoning text excluded; it cannot disable reasoning. Groq Qwen3.8 uses `none`. These differences remain part of the configurations and are not a causal reasoning ablation. A configuration change triggered by an API error or truncation must be recorded before main collection, with a new setup record. Never alter substantive questionnaire instructions to increase numeric response coverage after observing nulls.

## Response handling and analysis

Save raw responses, item values, model/provider metadata, settings, timestamps, and costs. Treat each questionnaire request as an administration. The 50 answers in one response are not 50 independent models or participants.

Validate item IDs, uniqueness, rating range, and output completeness. Accept a JSON object, optionally enclosed by a single Markdown JSON code fence, containing exactly the `ratings` mapping and all 50 original IDs. Accept integers 1-5 or null; reject booleans, strings, fractional numbers, duplicate IDs, and extra IDs. Preserve null, refused, malformed, truncated, and missing responses. A malformed or truncated administration supplies no domain score. Do not substitute neutral values or retry substantive answers until a usable profile appears.

Allow at most one additional HTTP attempt for a connection failure, HTTP 429, or HTTP 5xx. Wait at least the server's Retry-After when available; pause collection if that exceeds a minute. Do not rotate keys. An unresolved interrupted request is retained as an unknown-cost failure rather than replayed automatically. Save request reservations before network calls, and persist responses and usage immediately. Resume by administration ID without overwriting previous answers.

Calculate a domain mean only when all ten domain items have valid numeric ratings. Report the number of complete administrations for each model-domain pair. A profile based on fewer complete responses needs that qualification. If a domain is consistently unscorable, show it as unavailable rather than force a score.

The main table has one row per model and five domain means, with sample standard deviations and valid counts. A single observation has an undefined SD, not zero. A heatmap shows those same raw-scale means and leaves unscorable cells distinct. The interpretation describes larger, smaller, similar, or variable questionnaire scores. Small numerical gaps must not be presented as established differences. No hypothesis tests or human-population percentiles are planned. Any optional similarity analysis requires overlapping, sufficiently observed domains and cannot treat missing cells as zero.

Execute ten blocks, each containing one fresh administration of every eligible model in a reproducibly shuffled order using schedule seed 20261005. This prevents collecting all repeats of one model in a separate time window. The seed controls execution order only, not provider sampling. Before the first main request, save `data/frozen_manifest.json`, the exact prompt and instrument, code hashes, the schedule, a UTC timestamp, and this protocol. Freeze once. Any subsequent deviation needs a separate dated record.

## Limits and next step

The IPIP items are public and may be familiar to the models. Their human validation does not transfer automatically. The selected API configurations and one prompt language do not cover all possible model behavior. Repeated calls estimate variation under the recorded conditions, not long-term stability or downstream task performance.

At this amendment, credentials and model catalogs have been checked but no inference has occurred. Next, verify scoring and budget behavior with independent fixtures, run setup, freeze eligible configurations, collect the planned main attempts, and populate the manuscript from the retained records.

## Setup amendment before main collection

October 5, after the first twenty setup administrations and before any main data. All twenty candidates returned HTTP 200, with one transport retry. Format diagnostics showed that several models interpreted "a JSON object called ratings" as a bare item map or quoted the numeric ratings. The final instruction above now specifies the wrapper, unquoted integers, and absence of surrounding prose. This is a common response-format clarification. Item wording, order, response anchors, AI-self instruction, null option, and scoring do not change. Run a second setup administration for every candidate; retain the first batch as setup only. No trait averages were calculated to select candidates. The setup diagnostics did expose null counts and small response prefixes, so the local protocol is not a claim of complete blindness to setup content. The candidate count represents thirteen developers, correcting the earlier count of twelve. Before inference, Gemini's candidate endpoint also changed from a flex service tier to the explicitly pinned standard-price `google-vertex/eu` endpoint.

## Sources

- [Official IPIP-50 questionnaire](https://ipip.ori.org/new_ipip-50-item-scale.htm).
- [Official five-factor scoring key](https://ipip.ori.org/newBigFive5broadKey.htm).
- [Official scoring instructions](https://ipip.ori.org/newScoringInstructions.htm).
- [Nature measurement framework](https://www.nature.com/articles/s42256-025-01115-6), used as background on interpretation rather than copied as the study design.

## Completed collection and evidence audit

Main collection completed on October 5, 2026, with the frozen twenty-model roster and ten scheduled administrations per model. The collection window was 10:31-11:25 UTC. The primary analysis retains the frozen strict parser and all failures. No candidate was removed according to scores, null counts, or main response validity. Forty setup administrations remain separate. A harness timeout interrupted one DeepSeek request; resumption retained its unknown outcome and cost reservation rather than replaying it. This caused one missing administration. No questionnaire, endpoint, sampling, scoring, or sample-size changes occurred after freeze.

The resulting 200 main administrations include 163 format-valid responses, eighteen format-invalid responses, three truncated responses, fifteen exhausted HTTP failures, and one interrupted unknown outcome. Valid responses contain 6,787 numeric ratings and 1,363 explicit nulls. Scoring yields 565 complete domain-administration values, 81 available model-domain means, and thirty cells with all ten administrations. The strict parser can discard otherwise interpretable JSON with surrounding text or another structure; this is a limitation of the primary analysis, not evidence that those models have no personality.

| Claim | Evidence | Scope and status |
|---|---|---|
| The tested configurations express different questionnaire profiles | `results/model_profiles.csv`, generated Table 1, and the heatmap | Descriptively supported among available cells; not a causal developer, size, or architecture effect |
| Some profiles share a pattern of lower Extraversion and higher cooperation/order/ideas scores | GPT-4.1 mini and GPT-4o mini domain profiles, with cell-specific n and SD | Supported in the observed administrations; no universal assistant-personality claim |
| Variation and coverage differ between configurations | `results/administrations.csv`, sample SDs, and raw failure/null records | Supported within one collection window; not a long-term reliability test |
| The model means estimate a full personality independently of missingness | Incomplete domains and failed administrations | Not established; means condition on complete numeric domains |
| The questionnaire establishes human-like personality or downstream behavior | No independent behavioral or human-validation evidence in this design | Not established |
| The collection stayed within the authorized budget | Response-level usage, conservative reservations, and account reconciliation | Ledger $0.146131 below $0.50; direct API charges remain catalog estimates, with account values distinguished from response costs |

No inferential hypothesis tests, clustering, imputation, permissive post-hoc parser, or new similarity metric entered the primary analysis. The manuscript's examples come from the reported descriptive means. Code hashes and an independently transcribed scoring key support the arithmetic audit. A successful reproduction does not resolve the construct-validity, endpoint-default, or nonrandom-missingness limitations.
