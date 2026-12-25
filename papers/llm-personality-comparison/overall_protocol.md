# Overall-study reporting plan

## Reason and timing

The user asked for one account of all work, a complete model roster, stronger analysis, and coverage of prominent models listed by Artificial Analysis. This plan is retrospective. All three retained collection batches have already been inspected. They contain the same IPIP-50 items, scoring key, and final assistant-self prompt, but differ in generation controls and repeat counts.

The overall report includes every main-tested configuration from the original, extension, and modern manifests. Setup and editorial-review calls remain outside questionnaire results. The analysis does not relabel old models as current frontier models or count reasoning-effort variants from a leaderboard as models already tested.

## Analysis decisions

- Reconstruct every main outcome from the retained terminal response. Preserve failed, truncated, ambiguous, and interrupted outcomes in the accounting. Apply the existing deterministic recovery without filling nulls or inventing answers.
- Verify that requested model identifiers are distinct across batches and that the final user prompt is identical. Keep model-specific settings and batch labels in the supplement.
- Score a domain only when all ten published items are numeric, using the keyed sum divided by ten.
- Report a model-domain estimate with at least three complete scores and at least half its planned attempts. This retains the existing numeric thresholds of five out of ten for earlier models and three out of five for the recent panel. Apply eligibility by trait across the full roster rather than retaining only entirely complete profiles. The unified trait-wise presentation is a disclosed retrospective reporting change.
- Give every eligible configuration equal weight in domain summaries. Do not pool questionnaire answers as though fifty configurations were interchangeable replicates or give the ten-repeat set double model weight.
- Report means, sample SDs, observed ranges, coverage, model-specific numeric/applicability agreement, item missingness, and matched within-profile patterns. Use no overall personality-quality rank, human percentiles, or population significance test.
- Show sensitivity to requiring 40%, 50%, 60%, 80%, and 100% of planned attempts, always with at least three complete scores. Retain the strict-parser-only comparison to quantify the effect of format recovery.
- Present setting-stratified summaries alongside the full study. Differences between settings are confounded with model identity and are not causal effects of temperature, reasoning, or model age.
- Compare the roster with the current Artificial Analysis site for coverage planning only. Its intelligence benchmark is not an IPIP personality measure. Record missing prominent models and required access/budget before purchasing new calls.

## Resources and integrity

The $1 cumulative inference authorization remains binding. The original routing key had a separate $0.50 limit. The replacement supplied by the user had a $1 key limit, but did not reset project spending. The follow-up plans and all three failed Step setup limits are recorded in `frontier_protocol.md`. Existing raw records and frozen collection code are preserved.

## Completed scope and retrospective checks

Five main-data batches now contribute 55 distinct requested configurations and 460 main attempts. Two additional directories contain only Step setup-cap repairs and no main data. The five admitted final additions have three attempts each. No further inference is planned under the retained authorization. Exact whole-project accounting is reconstructed in `results/overall/budget.json`, including all earlier editorial calls.

The final analysis keeps the originally stated equal-model weighting and at-least-three/at-least-half rule. It adds two exploratory support checks after inspecting results. Entirely numeric questionnaire maps test whether the matched-profile ordering depends on different occasions supplying different traits. The common-item agreement analysis uses every configuration with at least one item rated numerically twice; its intersection is fourteen items across 53 configurations. Both checks select observed support and do not repair informative missingness. No confirmatory or causal interpretation is assigned to them.

The full-model roster, exclusions, settings, and eligible scores are published together. Prior publications and analysis outputs remain archived as history rather than being silently overwritten or presented as independent replications.

## Deeper descriptive analysis requested after ALL-1

The user judged the combined draft insufficiently analytical and requested verification that every model received every test. All responses and the prior summaries are already visible. The following are additional exploratory analyses of the same records, not a new experiment or confirmatory hypotheses. No new inference is authorized by this analysis plan.

1. **Participation.** Verify every recorded main request contains the same fifty published statements, ten per domain, every planned repeat is accounted for, and every item/domain enters analysis. Distinguish administration from usable output and eligibility. List setup-only candidates and analyses not evaluable because of insufficient numeric support.
2. **Equal-repeat stability.** For every eligible model-domain pair, enumerate all subsets of three complete domain scores. Three is the common observed minimum; using all subsets avoids selecting a favorable repetition. Compare only model pairs within the same planned-repeat setting. Count the fraction of Cartesian subset pairs retaining the full-sample mean ordering. Report 80%, 90%, 95%, and 100% stability cutoffs, ties separately, and sample/subset counts. These finite-data frequencies are not posterior probabilities, confidence levels, or independent replications. A three-score configuration has only one subset and cannot demonstrate resampling stability; report that degeneracy explicitly rather than counting it as strong evidence.
3. **Ordinal profile ordering.** Within the existing 21 complete-profile models, use only entirely numeric questionnaire occasions. Compare the keyed-category cumulative distributions of A, C, and I with E at cuts 1-4. First-order dominance requires all cumulative proportions to be no larger, with at least one strict difference. It implies a larger average under every strictly increasing recoding of the keyed categories, but does not calibrate latent psychological differences between domains. Report non-dominance and the Gemma exception without inferring a cause.
4. **Missing-answer bounds.** For all 55 main-tested configurations and all 275 domains, retain known keyed values and bound each unobserved position by 1 and 5, including explicit nulls and failed slots separately in the counts. Divide totals by all ten items and all planned attempts. These are hypothetical numerical-completion bounds, not imputed ratings or a claim that non-applicable experiences have latent numeric answers. Check which A/C/I-versus-E directions survive every bounded completion; ambiguous bounds are inconclusive, not negative findings. Contrast those results with complete-case selection.
5. **Item orientation.** In joint-complete occasions, compare positive-keyed and reversed negative-keyed item means, using equal model weight. Examine whether rejection of negative wording contributes differently from endorsement of positive wording. Keep item-content and polarity confounded; no randomized wording effect is estimated.

All outputs, not only favorable contrasts, will be retained. Keep the common-category assumptions, conditional selection, setting confounding, finite subsampling support, and bounded-completion assumption next to the relevant conclusions. A separately implemented verifier and nontrivial synthetic cases will check the new arithmetic and decision rules.

## ALL-4 correction after the exclusion audit

The user requested inspection of the forty excluded outcomes. Two normal-stop Llama 3.2 1B responses had all fifty explicit ratings and IDs but lacked the final closing brace. `closing_brace_recovery_protocol.md` specifies the narrow additional offline rule and independent raw-token check. This retrospective correction changes no raw record or value. It yields 422 usable maps, 178 eligible estimates, and 22 complete profiles; the common profile pattern holds in twenty. All derived analyses are recalculated. The earlier 420-response analysis remains in `archive/v9_pre_response_repair/`. The remaining 38 exclusions retain their original outcomes and the attempt denominator stays 460.

## ALL-5 fresh evidence audit

The user requested renewed factual verification after the ALL-4 export. `PUBLICATION_FACTCHECK.md` documents source-content, official instrument, metadata, model-label, raw-result, and partial-pilot checks. No main observation or numerical finding changes. Wording now distinguishes repeated requests from successful maps, full-mean ties from subset-pair ties, and keyed-category recoding from raw-option changes. The Shu summary names the actual perturbation metrics. Supporting material fixes the appendix cross-reference and records identity limits. The earlier full-study text is preserved in `archive/v10_pre_factcheck_all5/`.

The resource statements above describe the completed original comparison. The user later authorized up to $1 additional for the separate instruction pilot, as recorded in `data/completion_pilot/authorization.json`. Its partial records and spending are verified separately and excluded from the 460-attempt findings. This audit adds no inference purchases, no new experiment, and no confirmatory status to earlier exploratory analyses.

## ALL-6 reviewer-led revision

The user requested the title “A Comparison of LLM Personality Profiles” and a reviewer-led revision. ALL-5 has been read and preserved in `archive/v11_pre_reviewer_revision/`. The review identified interpretation and reporting weaknesses rather than a new data correction. The revision defines questionnaire profiles operationally, makes the selected complete-profile subset explicit, distinguishes complete-domain means from hypothetical all-position bounds, and gives numerator/denominator support for the stability percentages. These additions use already reported records and analyses, not a fresh experiment or a change to eligibility.

The reviewer also requested narrower language about rankings, the limits of zero observed SD, and within-setting configuration differences. The 95% stability cutoff remains a descriptive, retrospective convention, checked alongside existing alternative cutoffs. No new confidence level, population claim, hidden numerical value for a null answer, or causal model effect is introduced. `REVIEWER_REPORT.md` records each issue, the revision, supporting evidence, and questions that require new data. Existing sources and citations are retained and reverified. Raw collection records, frozen code, numerical exports, and figures remain unchanged.

## ALL-7 whole-paper copyedit

The user requested removal of filler and specifically identified the abstract's processing counts and scoring mechanics as excessive detail. ALL-6 is preserved in `archive/v12_pre_filler_edit/`. The revision removes redundant transitions, repeated result interpretations, and duplicated caveats while retaining the study design, reported findings, examples, and inference limits. The abstract focuses on substantive findings; operational counts remain in Methods/Results. No new observation, analysis, eligibility rule, or source is introduced. `COPYEDIT_NOTES.md` and `results/overall/copyedit_review.json` document the completed reading and exact before/after text.

## ALL-8 multi-perspective review

The user requested several simulated peer-review perspectives. `multi_review_protocol.md` records the plan after prior results were visible. `MULTI_PEER_REVIEW.md` records measurement, statistics, design, reproducibility, and writing findings and their disposition. The revision clarifies existing estimands/weighting and adds a descriptive request-provenance table reconstructed from main records, including permitted retries. Source hashes and an independent implementation check services, submitted routing/tier restrictions, returned provider labels, and client timestamp windows. No new inference, outcome selection, or scoring change is involved. Dependency versions and the limits of same-environment reproduction are now recorded explicitly. Behavioral validity, causal configuration effects, representativeness, and the unfinished pilot remain unresolved.

## ALL-9 abstract-only edit

The user requested removal of the named example and untested-behavior commentary from the abstract. The abstract now summarizes the study, complete-profile pattern, variation in between-model orderings, and coverage gaps. The manuscript body, references, data, and analyses are unchanged. `archive/v14_pre_abstract_edit/` preserves ALL-8; `results/overall/abstract_edit.json` links the new abstract to its evidence and verifies the unchanged body.
