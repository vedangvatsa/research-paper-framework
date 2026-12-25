# Revision protocol: complete-profile comparison and broader coverage

## Timing and rationale

October 5, 2026, after the first 200 main administrations and their published local draft. The user requested a comparison without the many unavailable cells and asked to keep broad model coverage. The first-round data and profile means have already been seen. This is a disclosed post-results revision, not a retrospective preregistration. The original frozen protocol, raw responses, and strict results remain reproducible.

The revised main comparison includes only models with at least five scorable administrations in **every** domain, out of ten attempts. Each domain still requires numeric ratings for all ten official items. Five is a practical minimum that avoids displaying means based on one or two answers and ensures that the sample SD exists. It is not a psychometric reliability guarantee. Excluded models and their coverage remain in the companion roster, and retained counts under thresholds of two, eight, and ten provide a coverage sensitivity check. No selection rule uses the magnitude or direction of a trait score.

## Format-only recovery

The first audit inspected examples of failed output. Llama 3.3 70B supplied explicit ratings with unquoted object keys, which the original strict JSON parser rejected. Other possible recoveries concern wrappers, surrounding prose/code fences, and numeric representations.

A deterministic parser may accept one unambiguous object containing all original item IDs. It may quote bare `ratings` or numeric object keys, wrap a bare item map, remove surrounding prose/code fences, accept unambiguous numeric strings 1-5 and integral numeric values, and interpret a quoted `null` as null. It must retain original item-value associations and preserve true nulls. It must reject duplicate keys, missing/extra item IDs, ambiguous alternative answers, out-of-range or nonintegral ratings, and truncated outputs. It never executes response text or asks an LLM to guess missing answers. Recovery flags and old/new parse statuses are saved for every administration.

The same revised parser is applied to the original and additional cohorts. Previously valid responses must retain identical ratings and domain scores. This is a change in format acceptance after observing failures; report both strict and recovered coverage. It is not a change in questionnaire wording, item selection, polarity, denominator, or substantive ratings.

## Additional cohort fixed before its responses

Test twenty additional distinct model IDs, bringing the planned sample to forty configurations. Each receives one separate setup administration and ten main administrations, regardless of its rating values or null counts. The additional candidates are GPT-4.1 nano, GPT-3.5 Turbo, Gemma 3 4B, Gemma 3 12B, Gemma 3 27B, Llama 3.2 1B, Llama 3.2 3B, Llama 4 Scout, Qwen2.5 7B, Qwen2.5 72B, Qwen3 32B, Mistral Nemo, Mistral Small 24B 2501, Nova Lite, Command A Plus, Nemotron 3 Super, GLM 5.3 Flash, MiniMax M2.5, Phi-4, and Granite 4 Micro.

These are affordable general-purpose instruction/chat configurations listed in the current catalog. The pool adds Microsoft and IBM to the original thirteen developers and expands within-developer coverage. It is a convenience sample rather than a census of current or strongest models. Exact IDs and endpoint metadata are frozen in `data/revision_v2/frozen_manifest.json` after access checks. Access/control failures can receive documented technical correction during setup. A non-applicable response or malformed substantive answer does not justify replacement or additional sampling.

Use the exact first cohort's final prompt, including the explicit null option, original item order, temperature 0.7, and 1,536-token output cap. Retain provider-default nucleus sampling and disable optional reasoning where the endpoint supports it. Use fixed OpenRouter provider tags, no fallback, parameter requirements, and price caps. Select the lowest advertised standard endpoint cost for 1,000 input and 600 output tokens, with developer and lexical tie-breaking as in the first cohort. Provider changes and collection cohorts are recorded rather than treated as identical implementations.

Run ten randomized blocks using schedule seed 20261006. Each block contains all reachable additional configurations. Up to three HTTP workers may overlap calls to shorten collection time, with a serialized reservation/launch gate and at least two seconds between launches. Request completion order is recorded. This differs from the first cohort's sequential transport and does not establish a causal cross-cohort comparison. Fresh independent conversations prevent response carryover. One additional transport attempt is allowed for connection failures, HTTP 429, or 5xx, respecting Retry-After. No key rotation or retry-until-numeric procedure is used.

## Cumulative budget and stopping

The original conservative ledger is $0.14613141101; the latest OpenRouter usage is $0.090577464 with $0.409422536 remaining on the key. The original $0.50 authorization and $0.48 operating ceiling apply **cumulatively**, not afresh. Every additional request reserves its worst-case envelope before launch, including all concurrent reservations, setup, failures, and retries. OpenRouter account metadata supplies a second check. Unknown-cost attempts keep their envelopes. Stop before a request that cannot fit. Do not add models or repetitions based on whether the comparison reaches a desired trait pattern or number of qualifying rows.

## Presentation and verification

The main table and figure contain only the coverage-qualified full profiles, with mean, sample SD, and per-domain n. No unavailable cells or invented replacements appear in that comparison. A coverage/exclusion CSV lists all tested models, including those omitted from the main panel and the rule they failed. State both tested and retained counts prominently. Selection by response availability limits generalization and may favor models that interpret human-oriented statements numerically.

Before release, independently recompute domain scores with the separately transcribed official key, verify the inclusion rule, confirm that previously valid ratings did not change, check every table/figure value, and preserve the first draft in `archive/v1/`. Update the manuscript's counts, methods, findings, limitations, and cost disclosure together. The original results remain a sensitivity record, not silently rewritten evidence.

## Setup compatibility log

The first extension setup reached eighteen candidates. GLM 5.3 Flash and MiniMax M2.5 rejected `reasoning.enabled=false` with HTTP 400 because reasoning is mandatory. Before main collection, their requests enable required reasoning and exclude its text from the returned answer. The token cap and questionnaire remain the same. Archive the failed setup attempts and prior request configurations, and perform a new setup request for each amended candidate. This is an API-compatibility correction, not a response-score selection.

The corrected GLM 5.3 Flash request then received two HTTP 429 responses identifying overload in the provider's shared pool. Before main collection, choose the next lowest-price compatible endpoint from the saved catalog and pin it for all main repetitions. This changes provider, not credential, and does not bypass an account quota. Preserve the failed setup requests and disclose the final provider in the configuration table.

The alternate GLM endpoint returned a truncated response at 1,536 tokens. Before main collection, raise only this mandatory-reasoning configuration's total output cap to 4,096, retaining its questionnaire and temperature. This allows room for required reasoning plus the 50-item answer and remains within the cumulative budget envelope. Record the exception rather than claiming an identical output cap for all models. Perform one more setup check; the main sample remains ten attempts, and truncation cannot trigger extra main answers.
