# Literature review and source-to-claim notes

The sections below preserve the literature-review history, including descriptions of the earlier eleven-model analysis. The current full-study content audit is `../PUBLICATION_FACTCHECK.md`, with fresh sources in `factcheck_all5/`. ALL-5 clarifies the Shu summary using the published Figure 1 and §5.3. Current results come from `results/overall/`, not the historical three-profile discussion below.

## Search and selection

This is a focused narrative review, not a systematic review. The search followed the two original empirical references and used title/topic queries in arXiv and Crossref for LLM personality measurement, reliability, consistency, prompt sensitivity, and role-play assessment. OpenAlex returned a rate-limit error and was not treated as a completed search. Generic web-search results were not used as evidence. A recalled arXiv identifier resolved to an unrelated optics paper and was excluded before citation.

Primary texts were retrieved and read for the methods and results needed by each claim. The six additional PDFs and text extracts are in `literature/sources/`; their URLs, page counts, and file hashes are in `source_manifest.json`. Original IPIP pages, the Nature framework, and the Royal Society article were verified during the earlier source audit. Publication metadata for the new ACL papers was checked against the Anthology and Crossref. The CSI source explicitly identifies itself as a preprint; its initial year is 2025 and the read version was revised in 2026.

## Evidence map

| Source | Material inspected | Supported use in the paper | Important boundary |
|---|---|---|---|
| Miotto, Rossberg, and Kleinberg (2022), *Who is GPT-3?* | Methods pp. 2-3; HEXACO results and temperature analysis pp. 4-5 | Early direct self-report work used HEXACO-60 and a human-values instrument; generation temperature affected several facets, and inter-facet correspondence with human data was mixed | One early model and a different inventory; similarity to a human mean is not construct validation |
| Jiang et al. (2023), *Evaluating and Inducing Personality in Pre-trained Language Models* | MPI construction/scoring pp. 4-5; evaluation and prompting pp. 6-7; behavioral induction discussion | MPI formalized Big Five assessment using IPIP-derived and BFI material at 120-item and larger scales; personality prompting changed elicited responses and vignette behavior | Prompt-induced expression is not the same target as an unassigned assistant's default self-description; the paper's stronger human-personality interpretation is not adopted here |
| Shu et al. (2024), *You don't need a personality test...* | Dataset/prompt variants pp. 2-4; consistency results pp. 6-7; discussion and limitations pp. 8-10 | Format, option, and negation perturbations can affect questionnaire answers; positive response consistency can coexist with poor negation consistency | Different instruments and answer formats; these results motivate limits, not a claim that all current models necessarily fail |
| Bodroža, Dinić, and Bojić (2024) | Original article abstract, methods, reliability tables, and interpretation | Agreement varies across models, traits, and instruments; short-run dispersion is distinct from temporal reliability | Their two-occasion design and instruments differ from five repeated calls within the current procedure |
| Serapio-García et al. (2025) | Main methods/results; reliability, convergent/discriminant/criterion validation; earlier numerical reproduction | Validation requires more than a plausible mean profile. Their larger framework tested 18 models with IPIP-NEO/BFI, varied prompts, and downstream relationships | Findings were conditional on models and prompting configurations. This study does not reproduce their validation design |
| Wang et al. (2024), *InCharacter* | Interview and assessment methods pp. 2-4; benchmark description and result interpretation | Open-ended interviews and external assessment offer a different approach to personality fidelity in role-playing agents; 32 target characters and 14 scales | Fidelity to an assigned character is not evidence of a default model's intrinsic personality; LLM judging introduces another measurement layer |
| Lee et al. (2025), *TRAIT* | Self-assessment limitations pp. 2-4; construction and auditing pp. 4-5; context variation pp. 5-6 | Scenario-based choices address refusal and robustness problems in direct self-report; item behavior changes with context | TRAIT uses a different 8,000-item scenario instrument and covers Big Five plus Dark Triad. Scores cannot be numerically pooled with IPIP-50 |
| Ma et al. (2025, revised 2026), *Beyond BFI* | Preprint introduction and method pp. 1-5 | The proposed CSI uses implicit sentiment associations rather than direct self-report, illustrating a move toward LLM-specific elicitation and behavioral checks | Its optimism/pessimism/neutrality construct differs from Big Five; authors' reported predictive validity does not validate IPIP-50 or establish human personality |

## Verified bibliographic identifiers

- Miotto et al. ACL Anthology `2022.nlpcss-1.24`, DOI `10.18653/v1/2022.nlpcss-1.24`, pp. 218-227.
- Jiang et al. NeurIPS 2023, arXiv `2206.07550v3`; conference year independently confirmed by PDF and Crossref (`10.52202/075280-0466`).
- Shu et al. NAACL 2024, Anthology `2024.naacl-long.295`, pp. 5263-5281.
- Wang et al. ACL 2024, Anthology `2024.acl-long.102`, pp. 1840-1873.
- Lee et al. Findings of NAACL 2025, Anthology `2025.findings-naacl.469`, pp. 8412-8452.
- Ma et al. arXiv `2503.20182v2`, preprint first submitted 2025, revised August 2026.

## Positioning the present study

The defensible contribution is a traceable current-model comparison of questionnaire-derived self-ratings, repeat-to-repeat response agreement, and trait-specific answer coverage under one explicit assistant-self instruction. It is not a new inventory, the first LLM personality study, or a validation of stable human-like traits. The review motivates separating three quantities that prior drafts conflated: whether a response can be parsed, whether a human-oriented domain can be scored, and whether a resulting score is behaviorally valid.

The new analysis quantifies panel-level patterns, bounded-scale ceiling effects, conditional item agreement, and the effect of coverage thresholds on substantive summaries. It also compares item orientations in the three fully observed models and decomposes the GLM-Astra Intellect/Imagination gap. These additions explain recorded response patterns without attributing them to an unobserved model mechanism.

## Final critique follow-up

- Bodroža et al., Methods 2.1-2.3, rechecked in the primary PMC article. The seven-model panel used two occasions five days apart; its instruments include BFI-2 (60 items) and HEXACO-100. The instruction was to pretend to be human, with an additional game framing when needed. Weighted kappa and ICC assessed agreement. This is a substantive elicitation and reliability-design contrast with the present null-permitting assistant-self prompt, not merely a different model roster.
- Jiang et al., MPI construction, extracted text lines 200-209. The inventory has 120-item and 1,000-item versions using IPIP-derived and BFI-S material. The present review identifies shared ancestry without asserting an unverified exact item-overlap count.
- Serapio-García et al., main methods and supplementary A.3.2-A.3.3, also recorded in `../llm-personality-replication/research_protocol.md`. Its 300-item IPIP-NEO and 44-item BFI, persona/instruction variation, and cross-instrument validation differ from this single fixed-prompt IPIP-50 comparison. The score scales are not interchangeable.
- Table 1 now places the present design beside prior designs, and the conclusion separately answers the three study questions. No claim of priority or exhaustive literature coverage has been added.

## Primary-source factual audit, FC-1

The eight cited research studies were rechecked in their primary methods/results, and publisher/arXiv metadata were refreshed. Details and source-to-claim decisions are in `../FACT_CHECK.md`. Six retained PDF text extracts were verified against their PDF bytes; full publisher/PMC text supplied the Nature and Royal Society checks.

- Miotto's six composite scores are described as trait scores. The main personality protocol was itemwise, and the Human Values Scale also had a response-memory condition (§3.4); the earlier summary omitted that condition.
- Shu standardized the material into yes/no prompts. Order/option consistency and negation consistency are perturbation measures, not this study's fixed-prompt repetition measure.
- Bodroža used a five-day within-model interval in two different collection periods. Human-norm elevations were model/trait-specific, not universal across seven models.
- Serapio-García used independent itemwise administration and varied biographic descriptions, item instructions and response framing; the base persona instruction itself remained fixed during measurement.
- InCharacter's assessment stage uses LLM-based option conversion or expert-style ratings. Reference character labels include human judgments; the scoring stage is not equivalent to independent clinical evaluation.
- TRAIT measures multiple-choice responses to described scenarios, not naturally occurring deployed interactions. The current null pattern is not directly validated by TRAIT or InCharacter.
- CSI v2 is cited as a preprint version. Its neutrality category includes inconsistency and reluctant/neutral responses (§3.4).

All referenced author names, titles, publication years, venues, and cited page ranges were checked against the corresponding primary publication or repository record. No bibliography entry required a numerical or authorship correction.
