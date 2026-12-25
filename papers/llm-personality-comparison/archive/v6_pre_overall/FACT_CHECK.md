# Factual audit, revision FC-1

## Scope and result

The audit checked the manuscript's numerical findings against retained main responses; questionnaire content against freshly retrieved official IPIP pages; literature claims against primary methods/results; and bibliographic details against publisher/arXiv records. It also compared submitted model identifiers with a refreshed public catalog and checked available first-party model documentation.

The primary trait estimates, sample counts, percentages, and plotted values required **no numerical correction**. The wording about common-item agreement needed a more complete count: there are **two** strict pairwise ordering reversals, not just the one example previously described. Several descriptions of prior studies and of submitted controls needed more precise attribution or scope. Corrections are detailed below rather than described as changes to raw observations.

The automated record audit is `python3 -B fact_check.py`; its output is `results/factcheck/record_claims.json`. The broader data/PDF audit remains `verify_modern.py`. Fresh source copies and retrieval hashes are in `literature/factcheck/`. The pre-correction R50-1 publication is preserved in `archive/v4_pre_factcheck/`, and its original ZIP remains available separately. No new model inference was purchased for this audit.

## Corrections and source-specific clarifications

| ID | Earlier wording or ambiguity | Corrected fact or scope | Evidence |
|---|---|---|---|
| F01 | Conclusion mentioned one between-model agreement reversal | Enumerating all 45 pairs among the ten comparable configurations finds two strict reversals: Gemini 3.8 Flash versus GPT-6.1 Sol, and versus Gemini 3.5 Flash-Lite | Independent raw-answer pair enumeration in `fact_check.py`, claim R11 |
| F02 | Miotto summarized only as an item-by-item design; six HEXACO scales called facets | Retained the itemwise personality procedure, identified the Human Values Scale, and added its response-memory condition. Used trait-score/correlation terminology for the six composite scores | Miotto PDF §§2.1-2.3, 3.2.2-3.2.3 and 3.4; extracted text lines 153-279, 679-713, 1254-1271 |
| F03 | Shu's consistency discussion could be read as fixed-format repeatability | The 693 questions were standardized to binary yes/no responses. High order/option consistency and poor negation consistency concerned prompt variants, not repeated administration of this paper's fixed Likert format | Shu PDF §§2-3 and results; lines 203-235, 285-305, 895-960 |
| F04 | Bodroža's two occasions could imply one shared collection period; elevated traits described generically | Each model was assessed twice with a five-day gap, but GPT-3 and the other models were collected in separate periods. Above-human-norm findings applied to particular model/trait subsets | Fresh primary article §§2.1-2.3 and Results/Discussion; `bodroza_article.txt` lines 117-130, 808 and 1209 |
| F05 | Serapio-García described with broad persona/instruction variation only | Clarified independent itemwise administration and variation of biographic descriptions, item instructions, and response framing. The fixed persona instruction itself was not the varied element in the measurement design | Publisher Methods and Discussion; `serapio_garcia_article.txt` lines 160, 182-184 |
| F06 | InCharacter's assessment stage described only as external | The interview interpretation/scoring stage is LLM-based, using option conversion or expert-style ratings, with human-perceived character labels as references | InCharacter PDF introduction and §3; lines 135-178, 279-388 |
| F07 | Scenario choices and generic behavioral language could imply observed deployed behavior | TRAIT's 8,000 items are hypothetical scenario multiple-choice tasks derived from BFI and Short Dark Triad material | TRAIT PDF abstract, §3 and §3.3; lines 18-25, 645-676, 763-777 |
| F08 | CSI described as work that remains a preprint and a generic neutrality construct | The cited version is explicitly a preprint. Its neutrality score includes inconsistent associations and neutral/reluctant outputs, not only literal neutral responses | CSI v2 PDF §§3.1-3.4, especially lines 381-406; arXiv v2 metadata |
| F09 | Missingness on human-oriented items connected directly to the concerns motivating both TRAIT and InCharacter | Those papers evaluate different elicitation tasks and did not directly test or validate this study's permitted-null patterns. The discussion now keeps that inference separate | InCharacter introduction; TRAIT §§2-3; current fixed prompt |
| F10 | Gemini 3.1 Pro called unavailable without an explicit study boundary | It could not be accessed for this study. The record shows quota rejection, not proof that the model did not exist or was globally unavailable | Two retained setup rejections for m47; candidate/catalog records |
| F11 | Native controls and absent personas could be read as assertions about backend implementation | Methods/S3 now describe submitted interface requests. The absence of study-added personas/history does not verify the absence of hidden service instructions or equivalent internal computation | Actual request payloads and frozen configurations; first-party interface documentation |

These are a mix of corrected attribution, narrowed statements, and added methodological precision. They do not imply that the original numerical dataset changed.

## Quantitative claim audit

| Claim group | Verified result | Evidence path |
|---|---|---|
| Roster and design | 12 screened candidates; 11 main-tested configurations; eight developer labels; five slots each | Frozen manifest and candidate roster; M01 |
| Response totals | 54/55 interpretable = 98.2%; 2,035 numeric + 665 null = 2,700 returned positions; 24.6% null | Independently read terminal response maps; R01 |
| Domain totals | 151 complete scores, 119 valid-map domains containing nulls, five failed-response slots; 31 eligible pairs use 145 scores and leave six below threshold | Independent item key and complete-domain rule; R02 |
| Coverage and complete profiles | All 55 coverage-table counts reproduced; complete profiles only for m46, m50 and m52; their coded A/C/I means exceed E | R03; `verify_modern.py` and complete profile table |
| Luna | 36 numeric ratings; four all-null maps; one complete Intellect assessment; no eligible estimate | R04 |
| Item missingness | Items 8 and 28 each null in 34/54 maps (63.0%); item 31 null in 32/54 (59.3%) | R05 |
| Named model means | All nineteen means explicitly compared in the prose matched exact rational recalculation | P-* claims in record audit; includes Qwen Emotional Stability 223/50 = 4.46 |
| Dispersion | Sonnet's three reported domains have exact zero observed SD; GLM Agreeableness SD rounds to 0.14; all model SDs/ranges verified | R06 and broader independent profile audit |
| Polarity summaries | Positive/negative counts and extrema reproduce the stated 25/25 Extraversion and 30/20 Agreeableness summaries | R07 |
| GLM-Astra decomposition | Gap 0.72; difficult-word contribution 0.16; four named contributions 0.10 each; combined 0.56/0.72 = 77.8%; both vocabulary means 5.00 | R08 |
| Own-support agreement | Stated percentages and denominators correct, including DeepSeek 43.0%/47 items, Sonnet 99.1%/47, Astra 90.8%/26 | R09 |
| Applicability | Luna 71.2%; Astra and Sonnet 100%; Luna has no item with two numeric answers | R10 |
| Common support | 25 items across ten configurations; 44.3%-100%; two pairwise reversals; all ten Intellect items and no Emotional Stability items | R11; independent common-support audit |
| Ceiling concentration | Nine of 32 eligible Emotional Stability assessments equal five, or 28.1% | R12 |
| Sensitivity | Agreeableness range expands 0.36 to 1.56 at threshold two; Conscientiousness range contracts 0.57 to 0.28 at threshold five; ES/I ranges remain 1.10/0.72 | R13 |
| Panel table | Eligible counts, medians, inclusive-interpolated Q1/Q3 endpoints, ranges, and median within-model SDs all reproduce | `audit_modern_details.py` from independent raw-score reconstruction |

## Literature and bibliography audit

| Reference | Verified substantive facts | Bibliographic result |
|---|---|---|
| 1. IPIP sample administration | Fifty items, displayed order, five anchors, explicit domain/polarity labels. The page presents suggested administration, not one mandatory standardized procedure | Correct official page and title; fresh source matches retained instrument exactly |
| 2. IPIP Big-Five key | Ten-item scales and polarity counts 5/5, 6/4, 6/4, 2/8 and 7/3 | Correct official page; human reliability coefficients on the source page are not claimed for the LLM data |
| 3. IPIP scoring | Negative items reverse 1↔5 and 2↔4; official scores are sums. This paper's divide-by-ten metric is explicitly defined | Correct official page and title |
| 4. Miotto et al. | HEXACO-60, 21-item HVS, GPT-3 DaVinci, temperature manipulation, response-memory HVS condition, mixed cross-score correspondence with human data | Authors, 2022 workshop, title and pp. 218-227 match the primary PDF and ACL record |
| 5. Jiang et al. | MPI 120/1,000-item versions using IPIP-derived and BFI-S material; personality prompting and vignette tests. Exact item overlap with IPIP-50 is not claimed | NeurIPS 2023 acceptance and v3 title/authors confirmed; original preprint dates to 2022 |
| 6. Shu et al. | 693 questions, 39 instruments, 17 models; binary standardization and format/label/order/negation changes | NAACL 2024, pp. 5263-5281, authors/title correct |
| 7. Bodroža et al. | Seven models; five-day within-model intervals; BFI-2 60 items and HEXACO-100; human-role prompts; weighted kappa and ICC; human-norm comparisons on qualifying scales | Royal Society Open Science 11, 240180 (2024), authors/title correct |
| 8. Serapio-García et al. | 18 models; IPIP-NEO-300 and BFI-44; itemwise/constrained response methodology; convergent/discriminant/criterion evidence; downstream text-generation analysis | Nature Machine Intelligence 7, 1954-1968 (2025); publisher metadata and methods verified |
| 9. Wang et al. | 32 characters, 14 scales; role-playing fidelity; interviews and LLM assessment with reference labels | ACL 2024, pp. 1840-1873, authors/title correct |
| 10. Lee et al. | 8,000 multiple-choice items; BFI/SD-3 seeds; context and prompt/option/paraphrase analyses | Findings of NAACL 2025, pp. 8412-8452, authors/title correct |
| 11. Ma et al. | CSI word associations; optimism/pessimism/neutrality labels; neutrality includes inconsistent/reluctant responses; different operational target from Big Five | arXiv 2503.20182v2: first submitted March 2025, revised August 2026; cited PDF labeled Preprint |

Primary PDFs for six research sources were re-read and their extracted text checked against the retained PDF bytes. The other two research articles were re-read from publisher/PMC full text. Reachability checks complement this content review and are not its substitute.

## Model identity and source limits

All eleven submitted model identifiers match the refreshed public catalog. First-party OpenAI model pages confirm the Astra, Luna and Sol identifiers and supported reasoning controls; Anthropic's current model documentation confirms Sonnet 5.5. Native Google website retrieval returned a transport error through the web tool. Its model labels are corroborated by retained direct API/model-list records and the refreshed public catalog; this audit does not misreport that failed website fetch as a successful first-party page inspection.

Catalog presence and returned identity labels do not cryptographically verify remote model weights, hidden prompts, or actual backend computation. Direct-provider invoices remain unverified. None of those hidden quantities is asserted as established in the corrected paper. Behavioral validity and independent human peer review also remain outside this factual audit's evidence.

## Scope of completion

Executed checks passed: 61 record/source-integrity assertions, the existing 44-test suite, independent reconstruction of all 151 complete domain scores and 31 eligible estimates, all supplementary tables, and all eleven reference URL checks. The rebuilt twelve-page PDF passed checks of 90 printed numeric values, both embedded figures, reference links, page boundaries, and the matching Desktop copy. Qualitative source support was reviewed separately as documented above. The primary profile CSV remains byte-identical to the pre-audit publication.

The manuscript's empirical results, instrument/scoring descriptions, cited study summaries, bibliographic details, and data-availability wording were checked within the evidence above. Factual and attribution corrections are recorded explicitly. This is not a guarantee that every possible future objection or unobservable service property has been resolved. The current output and package hashes are in `results/modern/verification.json` and `release/package_verification.json`.
