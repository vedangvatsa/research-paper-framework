# Factual audit, ALL-9

## Abstract-only revision

The user requested an abstract containing measured findings without a named example or commentary on an untested outcome. `audit_abstract_edit.py` verifies the 61-word abstract against the study's headline results and confirms that the title, author block, body, and references are byte-identical to ALL-8. The prior multi-perspective reading remains tied to its archived text; the current sentence reading and PDF checks use the new manuscript hash.

## Multi-perspective revision

`MULTI_PEER_REVIEW.md` records five simulated reviewer perspectives and the resulting changes. The manuscript clarifies scored profiles, response versus model weighting, nested observations, applicability agreement, and resource-based repeat allocation. These are descriptions of the existing design and computation. Its new Table S14 pointer leads to an independently reconstructed routing/window disclosure for 55 configurations and 500 main request records. All 45 routed configurations requested one provider tag and disabled fallback. Returned labels do not establish immutable backend weights.

`audit_multi_review.py --manuscript archive/v14_pre_abstract_edit/ipip50_comparison.md` verifies the ALL-8 reading. `audit_copyedit.py --manuscript archive/v13_pre_multi_review/ipip50_comparison.md` verifies ALL-7. `audit_abstract_edit.py` checks the current text and the unchanged body. Reproduction dependencies and limits are documented in `REPRODUCING.md`.

## Whole-paper copyedit

`COPYEDIT_NOTES.md` documents the ALL-7 removal of generic lead-ins, repeated summaries, and abstract processing details. Its 109-word abstract and 3,546-word prose/caption count describe that archived version. The current revision retains the concise approach; its exact counts and reading are in `results/overall/multi_review.json`. Raw records and analysis CSVs are checked separately by the independent verifiers.

## Reviewer-led revision

The title is now **A Comparison of LLM Personality Profiles**. `REVIEWER_REPORT.md` records the requested assessment and resulting revisions. Scientific quantities remain unchanged. New explicit arithmetic uses 22/55 = 40% complete-profile coverage, 284/463 = 61.3% and 279/377 = 74.0% ten-repeat stability shares, and five responses per model behind the 100-comparison example. These values already existed in the retained data and are checked against the independent exports.

The manuscript now distinguishes the complete-domain conditional mean from the hypothetical all-planned-position bounds, clarifies selected-subset inference, and avoids interpreting zero observed SD as determinism. Title-page and metadata checks verify the requested title in current outputs. ALL-5 text and evidence remain in `archive/v11_pre_reviewer_revision/`; `PUBLICATION_FACTCHECK.md` describes that preceding audit rather than claiming its old sentence counts apply to the new text.

## Retained source and provenance audit

`PUBLICATION_FACTCHECK.md` records the preceding source-content audit. The retained 24-source snapshot reproduces from its bytes, including six PDFs. All fifty administered statements, their order, domains, and polarity match the official sample and separate factor key. The eight research references match primary metadata. The ALL-7 source-scope reading is recorded in `COPYEDIT_NOTES.md` and the version-locked copyedit record.

The delivered ALL-4 export passed all 2,030 manifest hashes. All 55 requested identities match the public catalog; 53 configurations also have matching returned API labels. Command R7B and Command R omit the returned-model field. Saved API labels do not establish hidden weights. `results/factcheck_all5/provenance.json` retains the full per-model evidence. ALL-4 source and evidence are preserved in `archive/v10_pre_factcheck_all5/`.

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

The eight research-study summaries retain the shortened ALL-7 source-checked wording. The auditor matches that exact Related Work hash and the new manuscript's multi-review hash. All bibliography entries remain unchanged and are rechecked. `COPYEDIT_NOTES.md`, `PUBLICATION_FACTCHECK.md`, `literature/REVIEW_NOTES.md`, and the archived audits retain the source-specific evidence. Official IPIP pages establish item order, domain assignment, polarity, and reverse scoring; the paper defines its own divide-by-ten coded metric explicitly.

Miotto's response-memory condition, Shu's binary perturbation design, Bodroža's separate collection periods and human-role prompts, Serapio-García's independent itemwise/validation design, InCharacter's LLM assessment layer, TRAIT's hypothetical scenarios, and CSI's preprint/neutrality definition remain scoped to the original sources. Artificial Analysis is a coverage-planning source, not a personality benchmark.

The prose audit checks the 24 earlier source records and 24 fresh source records. `verify_publication_sources.py` independently re-extracts the fresh text, reconstructs the official instrument, and compares bibliography metadata. URL reachability supplements, rather than replaces, source-content review. Interpretations, proposed future work, and unobserved backend properties are not certified as empirical facts.

## Separate unfinished pilot

The later instruction pilot remains at 43 of 45 planned main administrations, with 42 usable maps and one network-failed outcome. Two Step requests remain unsent while the last access check returned HTTP 401. `audit_pilot_integrity.py` independently reconciles all 51 request records, frozen prompts/configurations/schedule, literal ratings, permitted retry, and receipt/reservation accounting. Its $0.285703614425 conservative ledger is separate from the original $0.94232365461 baseline, giving about $1.228027269035 cumulative. The paper does not claim final pilot effects. No new inference was purchased for this fact-check.
