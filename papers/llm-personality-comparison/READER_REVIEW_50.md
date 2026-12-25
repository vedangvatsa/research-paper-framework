# Fifty-reader-perspective review and resolutions

**Historical scope.** This record describes the R50-1 review and its then-current manuscript. The subsequent FC-1 factual audit is documented in `FACT_CHECK.md`. The R50-1 manuscript and verification referred to here are preserved in `archive/v4_pre_factcheck/`; the old review is not represented as a new independent review of FC-1.

## Method and scope

Fifty explicitly named perspectives were reviewed in ten five-perspective GPT-6 Luna calls, then adjudicated against the manuscript, primary-source notes, retained responses, and independent calculations. These are simulated reader lenses, not fifty independent people. The original draft and source/output hashes are preserved in `archive/v3_pre_reader50/`; raw critiques and their units are in `reviews/reader50/`.

A model suggestion is not automatically a verified defect. The count-reconciliation and Qwen Emotional Stability corrections proposed by two perspectives were wrong and were rejected using raw-data calculations. Public deposition is not claimed; the revised manuscript identifies the directly distributed R50-1 package and its access limits.

## Perspective-by-perspective record

### R01. Personality psychologist

- **R01.1 (revised).** This recasts Agreeableness, Conscientiousness, Intellect/Imagination, and Extraversion as psychological tendencies (“cooperation,” “preparation,” “social engagement”) when the measured evidence is prompted self-description. The paper otherwise carefully distinguishes elicited expression from enduring traits.
  - **Resolution.** Discussion now uses keyed domain self-ratings rather than translating them into observed cooperation or preparation.

### R02. Psychometric validity specialist

- **R02.1 (revised).** The manuscript appropriately calls the resemblance qualitative, but “prosocial self-presentation” invites a construct-level interpretation from scores on different instruments and prompts. The stated design does not establish convergence on a shared latent prosocial construct.
  - **Resolution.** The literature comparison distinguishes favorable questionnaire descriptions from a shared latent prosocial construct or behavior.

### R03. IPIP instrument specialist

- **R03.1 (clarified).** The paper says the published sample order was used but does not identify or document the exact wording presented after the assistant-oriented adaptation. This matters for checking fidelity to the published IPIP-50 items, including any changes to wording or polarity.
  - **Resolution.** Methods explicitly state unchanged item wording/order. The exact prompt, frozen instrument hash, and matching official-source snapshot are supplied.

### R04. Measurement-invariance researcher

- **R04.1 (revised).** The within-model comparison is transparent and appropriately limited, but it treats differences between domain means as directly comparable despite differing item content and polarity composition. The reported means are descriptive scale scores, not evidence that a one-point difference has equivalent meaning across domains.
  - **Resolution.** Cross-domain ordering is explicitly a coded-score comparison; equal spacing and lack of latent-trait calibration are stated.

### R05. Cognitive survey researcher

- **R05.1 (revised).** The manuscript does not reproduce the exact instruction or the wording used to explain the non-applicable option and response anchors in the main text. Because the study’s central target is how models interpret this framing, readers cannot assess the elicitation task from this summary alone.
  - **Resolution.** Methods quote the actual assistant-self and null instructions and give all five anchors; the supplement reproduces the complete prompt.

### R06. Clinical psychologist

No additional defect identified by this lens. The paper repeatedly distinguishes questionnaire self-ratings from human psychological traits and explicitly cautions against inferring emotional capacities or suitability.

### R07. Human-computer interaction researcher

No additional defect identified by this lens. The manuscript distinguishes assistant self-description from behavior and treats behavioral assessment as future validation, not as something observed here.

### R08. Philosopher of mind

No additional defect identified by this lens. It defines the operational target as responses to a specified instruction and disclaims instruction-free, prompt-invariant personality and human-like experience.

### R09. Behavioral validation researcher

No additional defect identified by this lens. The paper explicitly reports no downstream behavioral evidence and identifies independent behavior as necessary follow-up rather than claiming utility.

### R10. Response-style researcher

- **R10.1 (bounded).** The interpretation notes the keyed polarity pattern but does not assess whether the strong rejection of reverse-keyed items reflects acquiescence, response-style asymmetry, or socially desirable self-presentation. This leaves an important alternative explanation for the high Agreeableness, Conscientiousness, and Emotional Stability scores uncharacterized.
  - **Resolution.** Reverse-keyed summaries are retained as response diagnostics. The paper explicitly says they cannot distinguish acquiescence, social desirability, or other response processes.

### R11. Descriptive statistician

- **R11.1 (rejected_incorrect).** The reported coverage totals do not reconcile. Table 2 sums to 51 complete domain assessments, but §4.1 reports 31 eligible combinations and names only three models with five complete domains (15 assessments), two with three domains each (6), and three with one domain each (3), totaling 24. The three remaining models’ counts total 27, yielding 51 overall; the prose categories account for only 24.
  - **Resolution.** The proposed total of 51 is false. Raw records and Table 2 sum to 151 domain assessments; 31 cells have n>=3. Of these scores, 145 contribute to reported estimates and six fall below the threshold. Counts were retained and units clarified.

- **R11.2 (clarified).** The denominator conflicts with the stated coverage: Table 3 reports seven eligible Emotional Stability models, and the 3–5 assessment rule implies 21–35 domain scores, but the stated count of 32 is not derived or explained.
  - **Resolution.** The seven eligible Emotional Stability counts are 5+4+5+4+4+5+5=32; nine ceiling assessments give 28.125%, displayed as 28.1%. There was no numerical conflict.

### R12. Small-sample uncertainty specialist

- **R12.1 (clarified).** The manuscript appropriately calls these observed values, but the exact zero-SD claim is not accompanied by the underlying observed ranges or values, making it difficult to distinguish identical domain scores from rounding to two decimals.
  - **Resolution.** Sonnet's five complete scores are exactly identical in each reported domain before rounding. Supplement S1 supplies every observed minimum and maximum.

### R13. Missing-data specialist

- **R13.1 (already_bounded).** The estimand is clearly conditional, but the threshold sensitivity analysis changes only the minimum number of complete attempts; it does not show whether eligible model means change when the required attempts are restricted to a common subset or otherwise characterize within-model selection by answerability.
  - **Resolution.** The initial paper already restricted the target to complete attempts and denied that threshold checks fix answerability selection. That boundary is retained; item-support sensitivity is separately added for agreement.

### R14. Survey sampling specialist

No additional defect identified by this lens. The panel is explicitly purposive, not a census or representative sample; the manuscript limits conclusions to selected configurations and warns that domain model sets differ.

### R15. Ordinal measurement specialist

- **R15.1 (revised).** The analysis averages ordered response categories and then compares domain means. The manuscript describes the arithmetic but does not state the measurement assumption that category steps are treated as equally spaced; this limits interpretation of small numeric differences such as 0.19 points.
  - **Resolution.** The equal-spacing convention for ordered category codes and the absence of calibrated psychological distances are explicit.

### R16. Reliability statistician

No additional defect identified by this lens. The paper defines item-level pairwise agreement, specifies its conditional numeric-answer basis, acknowledges dependent pairs, and avoids presenting the measure as a chance-corrected reliability coefficient.

### R17. Paired-comparison specialist

No additional defect identified by this lens. The paper identifies when domain model sets differ, distinguishes unmatched panel medians from within-model comparisons, and limits the shared-profile claim to the three complete-profile models.

### R18. Sensitivity analyst

No additional defect identified by this lens. The paper reports how coverage thresholds change eligibility and selected contrasts, and explicitly treats those analyses as eligibility checks rather than corrections for missing ratings.

### R19. Bounded-scale analyst

No additional defect identified by this lens. The paper directly addresses ceiling scores, item orientations, and the limits of interpreting high scores, without equating them with human capacities.

### R20. Numerical fact checker

No additional defect identified by this lens. The reported counts and summaries are arithmetically consistent across the abstract, tables, results, and conclusion; source-data and visual verification would still require checking the accompanying materials.

### R21. LLM benchmark designer

- **R21.1 (clarified).** The selection rule is broad and subjective, so readers cannot reproduce why these eleven configurations were chosen from the screened panel. The limitation that this is not a census is useful but does not clarify selection within the panel.
  - **Resolution.** All twelve purposively chosen candidates underwent setup; all eleven available configurations entered main testing regardless of score or numeric completeness.

- **R21.2 (revised).** The paper appropriately limits causal interpretation, but readers cannot tell which controls varied or how that variation affects configuration-level comparability from the manuscript text.
  - **Resolution.** Methods distinguish native reasoning/JSON controls and unset sampling controls; Supplement S3 records actual identifiers and requested settings.

### R22. Prompt engineer

- **R22.1 (revised).** The text establishes fixed item order but does not say whether response labels/options were presented in a fixed order or whether the requested output schema constrained answer order. Those framing details can affect responses and are central to reproducing this prompt-conditioned benchmark.
  - **Resolution.** Methods specify ascending anchor order, the fifty-ID JSON map, and that object-key order was not constrained.

- **R22.2 (already_bounded).** This summarizes the persona framing but does not clarify whether the instruction explicitly assigned a distinct role/persona to each model or merely requested assistant self-description. That distinction affects interpretation of the elicited profile.
  - **Resolution.** The initial draft already excluded fictional personas. The exact shared instruction now makes the absence of model-specific persona assignment explicit.

### R23. Decoding researcher

- **R23.1 (revised).** “Minimum supported reasoning mode” is ambiguous across configurations and could imply a comparable low-reasoning condition despite the next sentence acknowledging non-identical controls.
  - **Resolution.** Removed the potentially unsupported minimum-setting claim. The text now describes requested low or disabled reasoning without equating computation across models.

- **R23.2 (clarified).** Five attempts estimate variation under the tested procedure, but the manuscript does not state whether attempts used independently sampled generations or deterministic decoding. The paper otherwise carefully avoids treating these as reliability coefficients.
  - **Resolution.** Temperature and generation seeds were not set. Native defaults and hidden behavior prevent a claim of identical or deterministic sampling.

### R24. Benchmark-contamination researcher

No additional defect identified by this lens. The paper acknowledges that the fixed public questionnaire may be familiar to models and limits claims to prompt-conditioned self-description. It does not infer memorization or treat familiarity as demonstrated contamination.

### R25. Model-version auditor

- **R25.1 (access_disclosed).** The manuscript calls the panel “current” and lists precise configuration identifiers, but supplies no version/alias identification rule or retrievable reference for verifying what those identifiers denote. The materials are described but not linked or otherwise identified in the paper.
  - **Resolution.** Companion package R50-1 supplies requested IDs, raw returned identities, frozen configurations, checksums, and a direct access route. The paper states that no public repository or persistent identifier has been assigned; immutable weights are not claimed.

- **R25.2 (revised).** “Recent” and “current” are time-relative labels, but the manuscript does not anchor them to a stated study reference point. This makes the selection description difficult to interpret later.
  - **Resolution.** Selection is anchored to October 2026, without exact collection timestamps in the paper.

### R26. Longitudinal researcher

- **R26.1 (revised).** The paper correctly distinguishes its design from a temporal reliability test, but the main results and conclusion repeatedly call the observed variation “within-procedure” without specifying whether attempts were temporally distributed or clustered. Fresh conversations establish context separation, not stability across occasions or model updates.
  - **Resolution.** Methods identify one short collection period and a blocked scheduled order, with no cross-occasion/update inference.

### R27. Experimental reproducibility reviewer

- **R27.1 (access_disclosed).** The manuscript makes reproducibility depend on accompanying materials but does not identify a stable public location, version, or inclusion of the exact questionnaire presentation and response-format instructions. The Research Materials statement lists artifact categories, not where or how to obtain them.
  - **Resolution.** A versioned directly distributed package, text-readable supplement, data dictionary, and runnable reproduction route identify the materials. Public deposition remains unassigned rather than fabricated.

- **R27.2 (revised).** The manuscript acknowledges a key control difference but gives no concise account of which settings varied by configuration or how unsupported settings were handled, limiting faithful reproduction and interpretation.
  - **Resolution.** Supplement S3 and the methods give configuration-specific control categories and handling of unrequested controls.

### R28. Data-extraction engineer

- **R28.1 (revised).** The extraction and normalization boundary is underspecified: readers cannot tell what formatting differences were normalized, how item-to-rating mapping was established, or how malformed, duplicate, and ambiguous responses were classified. These decisions could affect the reported 54 interpretable sets and coverage counts.
  - **Resolution.** Whole-set exclusion rules and permitted format changes are defined. All 54 valid current maps pass the strict validator; broader recovery adds none.

- **R28.2 (clarified).** The paper does not reconcile these totals with the one failed attempt and the 2,700 returned item positions. The wording leaves unclear whether the failed attempt is excluded from the denominator and how any other non-rating outputs are counted.
  - **Resolution.** The null share uses 54x50=2700 returned positions. The failed attempt's fifty positions are unobserved, not null. Domain slots partition into 151 complete, 119 containing nulls, and five failed-response slots.

### R29. Scientific software reviewer

- **R29.1 (verified_and_documented).** Table 3's Emotional Stability range is 3.90–5.00, which spans 1.10, but its listed IQR of 4.24–4.85 should be checked against the seven eligible means and the stated median of 4.55. The paper says source-review notes accompany the materials, but provides no reproducible claim-to-source validation route in the manuscript; numerical summaries and figure exports are therefore not auditable from the text.
  - **Resolution.** Independent raw-score calculations confirm Emotional Stability median 4.55 and inclusive quartile endpoints 4.2425 and 4.85. The displayed 4.24-4.85 is correct. The package adds a portable analysis/verification entry point.

- **R29.2 (access_disclosed).** No repository, supplement identifier, release version, or artifact locator is given, so the claimed source-to-output checks cannot be independently located or rerun.
  - **Resolution.** R50-1, its checksummed file manifest, and the reproduction instructions provide a direct-distribution locator. No nonexistent DOI or repository is claimed.

### R30. Metascience reviewer

- **R30.1 (clarified).** The paper discloses prior exploration but does not say whether it informed outcome choices beyond the listed design decisions, such as the reporting threshold, agreement metric, or item-decomposition contrast. This leaves the boundary between prespecified and exploration-informed analyses unclear.
  - **Resolution.** Methods distinguish the pre-main roster/prompt/key/threshold/agreement plan from exploratory named contrasts and subsequent sensitivity checks.

- **R30.2 (bounded).** Prior exposure is acknowledged only as a general limitation. The manuscript does not clarify whether exposure was assessed, whether the questionnaire was selected despite known familiarity, or how this limits interpretation of an assistant-self response profile.
  - **Resolution.** Training exposure was not measured; public-instrument familiarity is explicitly unresolved rather than inferred as contamination.

### R31. Closest-work specialist

- **R31.1 (clarified).** The comparison with MPI notes shared IPIP ancestry but does not establish whether the present 50 items are a subset of, or otherwise overlap directly with, the MPI item material. That distinction matters to the claimed closeness and novelty of the questionnaire comparison.
  - **Resolution.** The literature review explicitly states that exact MPI-IPIP-50 item overlap was not quantified. Shared ancestry is not a novelty claim.

### R32. Evidence-synthesis specialist

- **R32.1 (revised).** The review identifies relevant studies but gives no search, screening, or selection method. It therefore supports a focused narrative overview, not a comprehensive account of the field; the manuscript should make that boundary explicit.
  - **Resolution.** The review is explicitly focused narrative selection, with its purpose and non-exhaustive scope stated.

### R33. Citation librarian

- **R33.1 (documented).** The manuscript relies on three mutable IPIP webpages for the item wording, key, and scoring, but provides no archived or versioned source. A reader may be unable to verify that the cited pages match the administered item order and scoring used.
  - **Resolution.** The package includes the frozen fifty-item instrument/key, cached official questionnaire with item-level polarity, source metadata, and hashes. Reproduction does not depend on an unchanged live webpage.

### R34. Research historian

- **R34.1 (revised).** “Recent” is time-dependent, while the manuscript gives no main-response collection period. The access-date references point to October 2026, but do not establish when the tested configurations or responses were current.
  - **Resolution.** Selection period is October 2026; recency is no longer left unanchored.

### R35. Skeptical journal reviewer

- **R35.1 (revised).** The paper's strongest cross-trait conclusion is based on just three selected configurations, while most panel comparisons are trait-specific and conditional on complete answers. The text acknowledges this, but the abstract foregrounds pooled medians and may leave readers with a broader panel-level impression than the evidence supports.
  - **Resolution.** The abstract removes the juxtaposition of unmatched domain medians and confines the cross-domain result to the three complete profiles.

- **R35.2 (analyzed).** The agreement range is presented as a key answer to the repeatability question, but the number of items included differs by model and excludes items without repeated numeric answers. This makes the extremes difficult to compare as model-level repeatability.
  - **Resolution.** Added a common 25-item sensitivity check across ten configurations. It gives 44.3%-100% agreement and reverses the ordering of the two Gemini configurations, while exposing the selected support's limits.

### R36. Applied AI product reader

No additional defect identified by this lens. The paper explicitly limits product inference: it rejects overall rankings and says these scores do not justify task preference or downstream usefulness.

### R37. Alignment researcher

No additional defect identified by this lens. The manuscript distinguishes prosocial self-ratings from aligned behavior and safety, and explicitly disclaims behavioral validation and claims about alignment training.

### R38. Research ethics reader

- **R38.1 (clarified).** The disclosure is broad: it does not clarify which activities involved AI assistance or how human responsibility for checking the literature, data handling, analysis, and manuscript was maintained. That limits readers' ability to interpret the attribution.
  - **Resolution.** Disclosure specifies AI-assisted source reading, collection, coding, deterministic checks, and writing. It does not invent author approval or independent human review.

- **R38.2 (access_disclosed).** The manuscript does not state whether the retained raw responses and accompanying materials are shared in a form that protects any relevant confidentiality or access restrictions. This is a reporting check, not an allegation of improper handling.
  - **Resolution.** Direct distribution and the absence of public deposition are stated. The package omits credentials and is checked against stored credential values before writing.

### R39. Multilingual researcher

No additional defect identified by this lens. The study identifies its English questionnaire and assistant-oriented prompt, and repeatedly restricts inference to that procedure rather than claiming cross-language or cultural generality.

### R40. Accessible-document reader

- **R40.1 (revised).** The abbreviations are defined, but readers using the table apart from its note may not have accessible domain names; the compact codes also reduce screen-reader clarity.
  - **Resolution.** Table 2's domain legend is attached to the caption. Semantic HTML supplements use full domain names and explicit row/column headers.

- **R40.2 (added_material).** Captions explain the plotted marks but do not provide the underlying model-level values in a text equivalent. The manuscript gives only selected numerical results, so readers unable to inspect the images cannot recover every plotted estimate and range.
  - **Resolution.** Supplement S1 gives all 31 plotted means, sample SDs, minima, maxima, and counts in text; manuscript HTML links to it.

### R41. Non-specialist reader

- **R41.1 (revised).** “Opposite orientation” is abstract and may leave readers unsure what a high score means in this study.
  - **Resolution.** Higher Emotional Stability is explained as broadly corresponding to lower Neuroticism, without treating inventories as interchangeable.

- **R41.2 (revised).** “Positive-keyed” and “reverse-keyed contributions” are technical terms, and the meaning of a high reverse-keyed contribution is not immediately clear.
  - **Resolution.** Scoring includes the concrete negative-keying example raw one -> keyed five.

### R42. Graduate replication student

- **R42.1 (revised).** The exclusion rules are not operational enough to reproduce: the text does not specify how duplicate mappings, ambiguous mappings, or invalid ratings were identified, or how they affect an attempt’s interpretable-set status.
  - **Resolution.** Methods and the data dictionary specify original IDs, value types, uniqueness, whole-set rejection, and strict versus broader format recovery.

- **R42.2 (clarified).** The agreement denominator is underspecified when an item has more than two numeric answers: it is unclear whether only numeric-answer pairs are included, and whether items with exactly one numeric answer are excluded.
  - **Resolution.** The numeric-pair denominator n(n-1)/2, omission of items with fewer than two numeric answers, and exclusion of null-null pairs are explicit.

### R43. Technical copy editor

- **R43.1 (revised).** “Product-line configurations” is awkward and may suggest a technical configuration rather than a model offering; “developer” is also not defined as the organization behind the model.
  - **Resolution.** Replaced product-line wording with model configurations and identified the organizations as model developers.

- **R43.2 (revised).** The abbreviations are defined without consistent punctuation, and the table headers do not identify them as domain abbreviations until the note.
  - **Resolution.** Parallel E=... definitions now travel with Table 2's caption, and supplemental tables use full names.

### R44. Developmental editor

- **R44.1 (edited).** The evidence boundary is responsibly stated, but similar cautions recur across Results, Discussion, and Conclusion, making the argument feel repetitive.
  - **Resolution.** Shortened repeated coverage/capability caveats and made the conclusion focus on answers and the new comparison sensitivity.

- **R44.2 (edited).** The related-work section previews several scope limits that are repeated in Methods and later sections, while the transition into the study’s concrete contribution remains diffuse.
  - **Resolution.** Related work now ends with a concrete descriptive contribution rather than a list of claims the paper does not make.

### R45. Abstract-only reader

No additional defect identified by this lens. The abstract gives the panel size, attempt and interpretable-set denominators, coverage rule, headline domain pattern, repeatability range, and clear limits on inference.

### R46. Conclusion-only reader

- **R46.1 (rejected_incorrect).** This implies the three complete-profile models differ from one another on Emotional Stability, but the results say two of them both score 5.00 and only MiniMax differs. The wording blurs a two-at-ceiling pattern with a distinction across all three.
  - **Resolution.** The proposed Qwen Emotional Stability correction to 5.00 is false. Its five scores average 4.46 (223/50). The two Gemini configurations score 5.00, but only Flash-Lite is in the three-complete-profile subset. The conclusion now states the actual subset's 3.90-5.00 range.

### R47. Data-visualization specialist

- **R47.1 (revised).** The manuscript reports five domains, but Figure 1's caption names only four. Intellect/Imagination is assigned to Figure 2, yet the caption does not explicitly identify Figure 1 as a four-domain subset of the full profile.
  - **Resolution.** Figure 1 names its four domains and points to Figure 2 for the fifth.

- **R47.2 (revised).** These captions explain the mark meanings but do not state the plotted score scale. Readers cannot tell from the captions that the domain means and ranges remain on the 1–5 response metric.
  - **Resolution.** Captions state the horizontal 1-5 metric. The suggested reference to vertical scores was not adopted because the vertical axis lists models.

### R48. Grayscale and color-vision reader

No additional defect identified by this lens. No color encoding is specified in the manuscript captions; points, ranges, and text labels carry the stated information. Rendered-image accessibility remains a source-file check.

### R49. PDF production editor

- **R49.1 (verified_no_change).** The caption does not define the abbreviations E, A, C, ES, and I used in Table 2, although readers may encounter the figure separately from the table.
  - **Resolution.** The initial Figure 1 already spelled out the four domains; its panels do not use Table 2's abbreviations. Full names are retained, and Table 2's own legend is attached.

- **R49.2 (visually_checked).** The source contains image links and sizing directives, but no rendered output is supplied. Successful placement, legibility of plotted labels, and consistency between figure content and captions cannot be verified from manuscript text alone.
  - **Resolution.** The final rendered pages and both charts are inspected for clipping, placement, readable labels, scale, and matching captions; executable checks compare source-image pixels and printed values.

### R50. Research-data archivist

- **R50.1 (access_disclosed).** The statement promises a substantial reproducibility package but gives no repository, persistent identifier, access route, or version information. Readers cannot locate or cite the claimed materials.
  - **Resolution.** The paper identifies directly distributed version R50-1 and states the absence of public deposition. A checksummed companion archive is supplied; a stable public identifier still requires an actual release decision.

- **R50.2 (documented).** The paper identifies a current main-response set and separately retained historical exploratory data, but does not state how the released files distinguish these collections or define a stable record/model identifier across artifacts.
  - **Resolution.** DATA_DICTIONARY.md defines current versus historical cohorts, model/item/administration/HTTP-attempt IDs, null versus failed positions, metric meanings, and reproduction commands.

## Additional independent follow-up

H01: standardized decimal half-up display rounding; Gemini 3.8 Flash Intellect/Imagination 4.425 displays as 4.43, while unrounded values are unchanged.

The primary profile CSV is byte-identical to the pre-review snapshot. The new common-item comparison is explicitly exploratory and uses retained responses. No questionnaire observations, scoring key, main prompt, generation settings, or eligibility rule changed.

## Verification and remaining scope

All 50 perspectives and 53 candidate findings have a recorded disposition. The executable audit verifies 151 complete domain scores, 31 reported estimates, the 25-item/ten-configuration sensitivity check, and all supplementary data rows. Forty-four tests pass, all eleven reference URLs are reachable, and PDF checks cover printed values, figure pixels, links, and the matching Desktop copy.

Seven style-script flags were reviewed: two technical uses of robustness, one verbatim prompt quotation containing would, one counterfactual missing-rating sentence, and three exact reference titles containing colons. None supports changing scientific meaning or quoted titles.

Unresolved scientific questions remain the small purposive panel, native-control differences, one English framing/order, unmeasured training exposure, structural non-applicability, temporal stability, measurement invariance, and behavioral validity. The claims are bounded accordingly. Human author/peer review and public persistent deposition have not been asserted as completed.

Final evidence is in `results/modern/verification.json`. Manuscript SHA-256: `271839dc3200c0b0891b9506df527a157b906db5f0f5455b28c2bbef4f0544a2`.
