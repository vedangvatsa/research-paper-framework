# Factual audit, ALL-4

## Investigation of 420 versus 460

A fresh inspection of all forty excluded outcomes found a real parsing omission. Two normally finished Llama 3.2 1B replies already contained all fifty original IDs and complete ratings but lacked the last closing brace. The corrected offline reader preserves those values. An independent raw-token implementation confirms every rating directly from the unclosed text. No failed request was rerun, no item was filled, and no rating was changed.

The corrected results are **422 usable maps, 17,940 numeric ratings, 3,160 nulls, 1,481 complete domain assessments, 178 eligible estimates across 47 configurations, and 22 complete profiles**. The attempt denominator remains 460. Twenty complete profiles share the common A/C/I-above-E ordering; Gemma 3 4B and Llama 3.2 1B are exceptions. The new Llama profile has Emotional Stability 2.17, which changes that domain's lower endpoint. Every affected summary, sensitivity analysis, figure, and sentence was recalculated.

The 38 remaining exclusions have specific evidence:

| Cause | Count | Evidence |
|---|---:|---|
| Upstream rate limits | 23 | Terminal HTTP 429 responses; no answer map |
| Service unavailable | 1 | Terminal HTTP 503 response |
| Output limit reached | 9 | Length finish; no complete unambiguous map |
| Missing required item | 3 | Llama 3.2 1B maps omit item 2 |
| Invalid rating values | 1 | Llama 3.2 1B uses values such as 22 outside 1-5 |
| Interrupted with no saved response | 1 | Retained request/reservation, unknown result |

`RESPONSE_CORRECTION.md`, `closing_brace_recovery_protocol.md`, `results/overall/exclusion_audit/report.json`, and `response_repair_verification.json` provide the full trace. The latter confirms that all 22,900 other scheduled item records are unchanged. `archive/v9_pre_response_repair/` preserves the preceding analysis and initial forty-record audit.

## Current verification

`verify_overall.py` reconstructs every main outcome, item, domain score, eligible mean/SD/range, coverage count, and support analysis. It uses the independent literal readers and a separately transcribed key with rational arithmetic. Frozen collection/parsing modules and raw records remain unchanged.

`verify_deeper_analysis.py` independently checks 275 completion bounds, 66 ordinal contrasts, 110 polarity cells, 178 subset distributions, and all 1,930 within-setting pair comparisons. Eighteen of 22 complete-profile models pass all three ordinal directions. Twenty-six models pass the original-coded completion-bound condition. These are different sensitivity assumptions, not a combined invariance claim. The 95% subset cutoff is not a confidence level.

`audit_overall_paper.py` checks named prose numbers, source integrity, and the exact reviewed manuscript hash. `SENTENCE_AUDIT.md` maps every prose/caption sentence to its evidence and scope. The former vague missingness discussion now gives a concrete Sonnet example: items 8, 28, and 31 are null in all five responses, so usable item maps still lack Extraversion and Conscientiousness scores. A missing trait score is not a low score.

The PDF audit checks all quantitative tables, signs and comma-grouped numbers, both embedded figure pixel maps, twelve reference links, the author website link, separate author lines, page bounds, and blank header bands. The current author block is Vedang Ratan Vatsa followed by clickable `veda.ng`. The email is absent from the current PDF. Package/export hashes and credential scans are separate from scientific validity checks.

## Primary sources

The eight research-study summaries and first eleven bibliography entries preserve the previously source-checked reader edit; the audit checks that equivalence. `literature/REVIEW_NOTES.md` and the archived factual audits retain the detailed source-specific corrections. Official IPIP pages establish item order, domain assignment, polarity, and reverse scoring; the paper defines its own divide-by-ten coded metric explicitly.

Miotto's response-memory condition, Shu's binary perturbation design, Bodroža's separate collection periods and human-role prompts, Serapio-García's independent itemwise/validation design, InCharacter's LLM assessment layer, TRAIT's hypothetical scenarios, and CSI's preprint/neutrality definition remain scoped to the original sources. Artificial Analysis is a coverage-planning source, not a personality benchmark.

The audit checks sixteen retained primary-source pages, six PDF hashes/text extracts, and two Artificial Analysis snapshots. URL reachability supplements, rather than replaces, source-content review. Interpretations, proposed future work, and unobserved backend properties are not certified as empirical facts.

## Separate unfinished pilot

The later instruction pilot remains at 43 of 45 planned main administrations, with 42 usable maps and one network-failed outcome. Two Step requests remain unsent while the current key returns HTTP 401. Its $0.285703614425 conservative ledger is separate from the original $0.94232365461 baseline, giving about $1.228027269035 cumulative. The paper does not claim final pilot effects. No new inference was purchased for the ALL-4 correction or author update.
